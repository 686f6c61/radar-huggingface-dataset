# devabuilds/forge-56.3B-E2

## Resumen

forge-56.3B-E2 es un checkpoint de ensemble de tipo "mixture of experts" en sentido amplio, publicado por devabuilds, que combina dos redes de texto independientes: Torchcast Decision 31B y Torchcast Decision 27B. No es un modelo generativo generalista, sino un sistema de toma de decisiones y clasificacion: ejecuta ambas redes en cada peticion, alinea sus etiquetas de salida y agrega sus log-probabilidades mediante seis coeficientes aprendidos, agrupados en tres tipos de pregunta. El paquete no incluye los pesos de los modelos padre, que deben descargarse por separado.

El modelo esta orientado a tareas de decision estructurada (eleccion entre opciones nombradas, decisiones binarias y puntuaciones ordenadas) con soporte multilingue declarado en las etiquetas. Su relevancia practica radica en el protocolo de evaluacion publicado: sobre 2.352 peticiones de OpenDecisions, con dos A100 PCIe de 40 GB, el sistema completo logra un 90,67% de acierto en BF16 (Forge 31B E2) y un 90,09% de capacidad con la politica binaria por defecto, con una latencia mediana de 245,0 ms y un percentil 95 de 785,1 ms por decision.

La licencia es restrictiva: uso exclusivamente no comercial, con herencia de terminos CC BY-NC 4.0 del padre de 27B y de la politica de uso prohibido de Gemma. La arquitectura interna de cada padre no esta detallada en la informacion disponible; el checkpoint declara 56.322.218.258 valores de modelo de texto entre las dos redes, mas 700.809.216 escalas de grupo calculadas en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos redes de texto independientes (Torchcast Decision 31B y 27B) con pooling de log-probabilidades aprendido; arquitectura interna de cada padre no disponible |
| Parametros totales | 56.322.218.258 valores de modelo de texto (segun forge.json), mas 700.809.216 escalas de grupo calculadas en carga |
| Parametros activos | No aplica como MoE clasico; ambas redes se ejecutan en cada peticion |
| Longitud de contexto | 16.384 tokens por decodificador (limite independiente por red) |
| Tipos de cuantizacion | Cuantizacion solo de pesos con signo de 8 bits (W8A16) en grupos de 64, aplicada a capas feed-forward interiores de ambos modelos y proyecciones de atencion interiores del 31B; embeddings, primer y ultimo bloque, capas recurrentes y calculos de salida en mayor precision |
| Idiomas soportados | Multilingue (etiqueta declarada); lista concreta no disponible |
| Licencia | apache-2.0-with-cc-by-nc-4.0-parent (uso no comercial unicamente) |
| Formato de pesos | Pesos PyTorch (libreria pytorch); los padres se descargan por separado con snapshot_download |

## Arquitectura y entrenamiento

El sistema ejecuta dos redes neuronales de texto de forma simultanea sobre cada peticion y alinea sus etiquetas de salida. La agregacion por defecto utiliza seis coeficientes aprendidos que agrupan log-probabilidades dentro de tres tipos de pregunta. Existe un modo opcional de transferencia de perfil que ajusta la confianza, y un modo `shaped=True` que aplica un segundo ajuste de confianza. La regla estatica se selecciono mediante validacion cruzada por grupos en cuatro pliegues sobre 2.712 preguntas de ajuste.

La cuantizacion W8A16 se aplica de forma selectiva: capas feed-forward interiores de ambos modelos y proyecciones de atencion interiores del modelo de 31B, dejando en mayor precision embeddings, primer y ultimo bloque, capas recurrentes y calculos de salida. El runtime de inferencia verifica la fuente exacta de FLA (Flash Linear Attention) y fija seis configuraciones de forward. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Toma de decisiones estructurada: eleccion entre opciones nombradas, decisiones binarias y puntuaciones ordenadas.
- Clasificacion de texto con salida de distribucion de probabilidad (log-probabilidades agregadas).
- Modo de decision binaria con politica por defecto que eleva la probabilidad lider a al menos 0,801 salvo en empates exactos.
- Acceso a la distribucion cruda mediante `commit=False` y campo `forecast` inspeccionable.
- Ajuste opcional de confianza mediante `shaped=True` y transferencia de perfil.
- Soporte multilingue declarado en las etiquetas del modelo.
- No dispone de interfaz multimodal.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso de agentes.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe un estado y una pregunta de tipo eleccion con criterios nombrados y devuelve la categoria mas probable con una distribucion de confianza utilizable para escalado automatico.
- Clasificacion binaria de riesgo en pipelines de moderacion: la politica binaria por defecto (umbral efectivo de 0,801) reduce falsos positivos en decisiones de si/no sobre contenido.
- Sistemas de recomendacion con puntuaciones ordenadas: el soporte de ordered scores permite rankear alternativas con una distribucion calibrada, aprovechando el Brier de 0,09358 medido en la evaluacion local.
- Extraccion de decisiones en formularios y encuestas: el modelo responde preguntas de eleccion con opciones etiquetadas (A, B, ...) sobre un estado textual, adecuado para normalizar respuestas abiertas.
- Evaluacion de politicas de negocio: dado un estado y una regla, el modelo emite una decision con probabilidad asociada, util para auditoria y revision humana asistida.
- Investigacion en calibracion y ensembles: el sistema publica digests de evaluacion y permite comparar pooling estatico frente a transferencia de perfil, lo que lo hace util como banco de pruebas metodologico.
- Analisis de decisiones multilingues: con la etiqueta multilingue declarada, puede aplicarse a clasificacion de intenciones en varios idiomas, aunque la lista concreta de idiomas no esta disponible.

## Benchmarks y rendimiento

Evidencia interna (forecasts BF16 archivados sobre 761 grupos internos adicionales, antes de la compresion de pesos; no mide la inferencia de este paquete):

| Sistema | Accuracy | Brier | NLL |
|---|---:|---:|---:|
| Padre 31B | 86,99% | 0,19151 | 0,33623 |
| Mezcla estatica | 88,04% | 0,17364 | 0,29051 |
| Mezcla con perfil | 88,04% | 0,18292 | 0,32169 |

Evaluacion de peticion unica con runtime W8A16 sobre dos NVIDIA A100 PCIe de 40 GB, 2.352 peticiones de OpenDecisions sin recortar prompts:

| Replay local | Correctas | Capacidad bruta | Perdida Brier |
|---|---:|---:|---:|
| Forge 31B E2, BF16 | 2.211 | 90,67 | 0,09603 |
| Forge 56.3B E2, W8A16 | 2.216 | 89,15 | 0,09358 |

El modelo mayor corrigio 21 decisiones y perdio 16; el intervalo bootstrap pareado al 95% para el cambio en acierto superior fue de -0,30 a +0,69 puntos porcentuales sobre 2.019 grupos. La capacidad bruta cayo y el modelo mayor fue mas lento. La politica binaria por defecto rinde 90,09 de capacidad en el mismo replay. Latencia mediana de 245,0 ms y percentil 95 de 785,1 ms por decision, excluyendo 397,1 s de carga en frio. El autor advierte que el conjunto se ha examinado repetidamente y que estas cifras son diagnosticos de proyecto, sin puntuacion sellada ni posicion independiente en leaderboards.

## Requisitos de hardware

- VRAM estimada: al menos 40 GB de memoria de dispositivo por GPU, segun el diseno del runtime; el consumo real depende de la peticion.
- GPUs recomendadas: dos NVIDIA A100 PCIe de 40 GB (configuracion evaluada); el runtime exige dos dispositivos CUDA.
- No cabe en GPU de consumo: el requisito de dos dispositivos con 40 GB cada uno descarta RTX 4090, 3090 y similares.
- Despliegue: runtime propio (`serve.load` y `decision_api.decide`) sobre Python 3.12 limpio, con el checkout en el import path, dos dispositivos CUDA y las dependencias de requirements.txt; requiere FLA con fuente verificada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 245,0 ms y p95 de 785,1 ms por decision en la configuracion evaluada; carga en frio de 397,1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (replay local) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forge-56.3B-E2 (W8A16) | 56,3B en dos redes | 16.384 por decodificador | 90,67 capacidad bruta; Brier 0,09358 | No comercial (herencia CC BY-NC 4.0) | Pesos padres separados |
| Forge 31B E2 (BF16) | 31B | 16.384 | 90,67 capacidad bruta; Brier 0,09603 | No disponible | Pesos padres separados |
| Torchcast Decision 31B (padre) | 31B | No disponible | 86,99% accuracy; Brier 0,19151 | No disponible | Hugging Face (revision fijada) |
| Torchcast Decision 27B (padre) | 27B | No disponible | No disponible | Terminos propios (LICENSE-27B) | Hugging Face (revision fijada) |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente no comercial: la licencia hereda terminos CC BY-NC 4.0 del padre de 27B y la politica de uso prohibido de Gemma; el Apache solo cubre la implementacion y el readout ajustado.
- El paquete no incluye los pesos de los modelos padre; hay que descargar los tres repositorios antes de importar `serve`.
- Las cifras de benchmarks son diagnosticos de proyecto sobre conjuntos examinados repetidamente, sin validacion independiente ni posicion en leaderboard.
- La cuantizacion W8A16, el batching y las diferencias de driver pueden alterar las predicciones; ocho predicciones cambiaron respecto a la version BF16 archivada.
- El modelo mayor no mejora de forma estadisticamente significativa al menor en el replay local (intervalo bootstrap de -0,30 a +0,69 puntos) y es mas lento.
- Cada decodificador tiene un limite de 16.384 tokens y puede recortar entradas largas.
- No hay interfaz multimodal ni soporte documentado de tool calling o agentes.
- La lista concreta de idiomas soportados no esta disponible; solo la etiqueta multilingue.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- El runtime exige la fuente exacta de FLA y fija seis configuraciones de forward; cambios en dependencias pueden romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/devabuilds/forge-56.3B-E2
- Padre Torchcast Decision 31B: https://huggingface.co/torchcast-ai/torchcast-decision-31b/tree/9f59dd971a096d7082690a5cda5aa63561473fc9
- Padre Torchcast Decision 27B: https://huggingface.co/torchcast-ai/torchcast-decision-27b/tree/840d00eb23eac3dd3ecbf3ce2df4cee08d968c1d
- Licencia del padre 27B: https://huggingface.co/torchcast-ai/torchcast-decision-27b/blob/840d00eb23eac3dd3ecbf3ce2df4cee08d968c1d/LICENSE
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Ficheros del repositorio citados en la model card: forge.json, checks.json, LICENSE-27B, NOTICE, requirements.txt (en el repositorio de Hugging Face)
