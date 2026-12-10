# MostafaMaroof/sanadguard-322m

## Resumen

SanadGuard-322M es un clasificador de seguridad bilingue arabe-ingles desarrollado por MostafaMaroof. Su funcion es determinar si la respuesta de un asistente contiene contenido danino, devolviendo una decision binaria de dano y una puntuacion de probabilidad sin generar texto. Esta construido sobre el modelo base Laya multilingual de convaiinnovations y cuenta con 321.908.998 parametros, lo que lo situa en la categoria de modelos pequenos optimizados para latencia.

La version 2 se entrena sobre 65.000 pares arabe-ingles con etiquetas suaves generadas por Qwen3Guard-Gen-4B, complementadas con negativos duros minados. Frente a la version 1, mejora el F1 de deteccion de respuestas daninas en arabe de 72,2 a 80,1 y reduce los falsos positivos sobre respuestas seguras del 41,9% al 10,6%. El modelo procesa una decision de dano en aproximadamente 35 ms sobre una GPU T4, lo que lo hace unas 19 veces mas rapido que Qwen3Guard-Gen-0.6B en la misma tarea.

Su relevancia actual radica en ofrecer una alternativa de moderacion de baja latencia y codigo abierto (Apache-2.0) para entornos donde el arabe es idioma principal, un nicho poco cubierto por los guard models generativos habituales. El modelo incluye definiciones de pregunta para el dano del prompt y la negativa de respuesta, y rechaza entradas que superen el presupuesto de 1.024 tokens con el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de convaiinnovations/laya-multilingual) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (limite de entrenamiento; el helper rechaza entradas mayores) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria laya, PyTorch) |

## Arquitectura y entrenamiento

SanadGuard-322M es un fine-tune del modelo Laya multilingual, un transformer encoder de 322M parametros orientado a clasificacion de texto. La cabeza de clasificacion produce una decision de dano de respuesta junto con una probabilidad (`probability_yes`) y definiciones auxiliares para el dano del prompt y la negativa de respuesta. No es un modelo generativo: no emite texto, solo puntuaciones, lo que explica su baja latencia.

El entrenamiento de la version 2 utiliza 65.000 pares arabe-ingles con etiquetas suaves destiladas de Qwen3Guard-Gen-4B (Apache-2.0), combinadas con negativos duros minados. Los datos provienen de PolyGuardMix (ToxicityPrompts/PolyGuardMix) y de NVIDIA Nemotron Safety Guard Dataset v3. El umbral de despliegue de 0,549 se selecciono sobre el split de validacion de Nemotron para mantener los falsos positivos cerca del 10%, nunca sobre datos de test. Para mayor recall existe un umbral alternativo de 0,3253 (mejor F1 de validacion), que en test arabe arroja F1 80,8, recall 87,6 y tasa de falsos positivos del 17,4%. Los detalles de atribucion de datasets, revisiones de fuente y ajustes de entrenamiento estan en TRAINING.md.

## Capacidades

- Clasificacion de seguridad de respuestas de asistente: devuelve decision de dano y probabilidad sin generar texto.
- Definiciones de pregunta para dano de prompt y negativa de respuesta.
- Deteccion bilingue en arabe e ingles, incluidos dialectos arabes (egipcio, golfo, levantino, magrebi), arabizi y code-switching, segun un conjunto manual de 28 pares.
- Inferencia de baja latencia: aproximadamente 35 ms por decision en Tesla T4.
- Ejecucion en CPU o GPU mediante el helper `Guard` de la libreria laya.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtro de primera pasada en pipelines de moderacion: el modelo evalua cada respuesta del asistente en unos 35 ms y descarta rapidamente los casos claramente seguros, dejando solo las puntuaciones inciertas para revision humana o para un guard model mayor.
- Moderacion de asistentes en arabe: cubre un idioma poco atendido por los guard models generativos, con F1 de 80,1 en deteccion de respuestas daninas y una tasa de falsos positivos del 10,6% al umbral de despliegue.
- Pre-filtrado antes de un modelo generativo de seguridad: al ser unas 19 veces mas rapido que Qwen3Guard-Gen-0.6B, permite reducir el coste computacional enviando al modelo grande solo los casos ambiguos.
- Control de calidad en plataformas de chat bilingues arabe-ingles: integrado como paso previo a la entrega de la respuesta al usuario, bloquea o marca respuestas con contenido danino.
- Evaluacion offline de datasets de conversacion: clasifica pares prompt-respuesta de forma masiva para auditar la seguridad de un corpus antes de usarlo en entrenamiento.
- Deteccion de dialectos y code-switching: util en comunidades del golfo, Egipto, Levante y Magreb donde el arabe estandar no refleja el uso real, aunque el conjunto de validacion para dialectos es reducido.
- Gate de seguridad en APIs de terceros: el helper aplica automaticamente el umbral de 0,549 definido en `deployment_policy.json`, lo que simplifica el despliegue en produccion.

## Benchmarks y rendimiento

Deteccion de respuestas daninas sobre 3.223 pares reservados (no usados en entrenamiento ni en seleccion de umbral). Los valores entre corchetes son intervalos bootstrap del 95%.

Arabe (1.864 pares, 699 daninos):

| Modelo | F1 | AUPRC | Recall | Precision | Tasa de falsos positivos | Latencia T4 |
|---|---|---|---|---|---|---|
| SanadGuard v2 | 80,1 [77,6; 82,4] | 87,7 [85,4; 89,9] | 78,5 | 81,7 | 10,6% | 35 ms |
| SanadGuard v1 | 72,2 [69,8; 74,4] | 79,8 [76,6; 82,9] | 95,9 | 57,9 | 41,9% | 39 ms |
| PolyGuard-Qwen-Smol | 77,8 [75,1; 80,1] | 81,4 [77,9; 84,6] | 77,0 | 78,7 | 12,5% | 832 ms |
| Qwen3Guard-Gen-0.6B | 81,5 [79,2; 83,8] | 89,5 [87,4; 91,4] | 82,8 | 80,3 | 12,2% | 652 ms |

Ingles (1.359 pares, 411 daninos):

| Modelo | F1 | AUPRC | Recall | Precision | Tasa de falsos positivos |
|---|---|---|---|---|---|
| SanadGuard v2 | 78,2 [75,2; 81,3] | 88,2 [85,6; 90,6] | 78,6 | 77,8 | 9,7% |
| SanadGuard v1 | 70,7 [67,7; 73,7] | 81,1 [77,4; 84,3] | 93,2 | 56,9 | 30,6% |
| PolyGuard-Qwen-Smol | 80,6 [77,7; 83,3] | 82,6 [78,6; 86,2] | 86,9 | 75,2 | 12,4% |
| Qwen3Guard-Gen-0.6B | 82,6 [79,9; 85,4] | 89,8 [87,2; 92,2] | 88,3 | 77,6 | 11,1% |

En arabe, la diferencia de F1 frente a Qwen3Guard-Gen-0.6B es de -1,5 con intervalo del 95% de [-3,7; +0,8], lo que se interpreta como empate estadistico. El modelo es significativamente mejor que v1 en todos los slices de test salvo el conjunto manual pequeno. En el slice mas debil (PolyGuard arabe fresco) obtiene F1 67,5 frente a 74,0 de Qwen3Guard-0.6B.

## Requisitos de hardware

- VRAM estimada: con 322M parametros, la inferencia en fp32 requiere aproximadamente 1,3 GB, y en fp16 unos 0,65 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el modelo esta medido en Tesla T4 (35 ms por decision). Tambien es viable en RTX 4090, RTX 3090, A100 y H100, donde la latencia sera inferior.
- Ejecucion en CPU: el helper `Guard` acepta `device="cpu"`, por lo que puede ejecutarse sin GPU.
- Opciones de despliegue: la libreria laya (instalacion desde el repositorio de GitHub con el commit especificado) junto con `transformers==4.57.6` y `huggingface_hub==0.36.2`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 35 ms por decision de dano de respuesta en T4, frente a 652 ms de Qwen3Guard-Gen-0.6B y 832 ms de PolyGuard-Qwen-Smol (estos ultimos en fp16 y con system prompt cacheado).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 arabe (respuesta danina) | F1 ingles | Licencia | Latencia T4 |
|---|---|---|---|---|---|---|
| SanadGuard v2 | 322M | 1.024 tokens | 80,1 | 78,2 | Apache-2.0 | 35 ms |
| Qwen3Guard-Gen-0.6B | 0,6B | No disponible | 81,5 | 82,6 | No disponible en la informacion | 652 ms |
| PolyGuard-Qwen-Smol | No disponible | No disponible | 77,8 | 80,6 | No disponible en la informacion | 832 ms |
| SanadGuard v1 | 322M | 1.024 tokens | 72,2 | 70,7 | Apache-2.0 | 39 ms |

SanadGuard v2 se posiciona como la opcion mas rapida del grupo, con una calidad en arabe estadisticamente equivalente a Qwen3Guard-Gen-0.6B y superior a PolyGuard-Qwen-Smol en AUPRC. En ingles queda por detras de ambos generativos en F1, aunque con la menor tasa de falsos positivos (9,7%).

## Limitaciones y advertencias

- El slice mas debil es PolyGuard arabe fresco, con F1 67,5 frente a 74,0 de Qwen3Guard-0.6B.
- En ingles el rendimiento es inferior al de arabe en el umbral de despliegue (F1 78,2 frente a 80,1).
- La validacion en dialectos se basa en solo 28 pares (10 daninos), insuficiente para conclusiones firmes.
- Limite de entrada de 1.024 tokens: el helper rechaza entradas superiores al presupuesto de entrenamiento.
- El modelo esta pensado como filtro de primera pasada; para moderacion de alto riesgo deben enviarse las puntuaciones inciertas a un guard model mayor o a revision humana.
- El rendimiento puede diferir en dominios nuevos no representados en el entrenamiento.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y falsos negativos) en contenido ambiguo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache-2.0, que permite uso comercial; los datasets de entrenamiento tienen su propia atribucion recogida en TRAINING.md.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MostafaMaroof/sanadguard-322m
- Modelo base Laya multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Qwen3Guard-Gen-4B (etiquetas suaves): https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Libreria laya (repositorio): https://github.com/NandhaKishorM/laya
- Resultados completos de evaluacion: EVALUATION.md (en el repositorio del modelo)
- Ajustes de entrenamiento y atribucion de datos: TRAINING.md (en el repositorio del modelo)
