# cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated

## Resumen

CyberNeurova-Qwen4-35B-A3B-abliterated es una version "abliterated" (con los filtros de seguridad eliminados a nivel de pesos) del modelo Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario cyberneurova en Hugging Face y mantiene la arquitectura original intacta: un transformer MoE hibrido con 40 capas (30 de atencion lineal GatedDeltaNet y 10 de atencion completa), 256 expertos enrutados con 8 activos por token y soporte multimodal vision-lenguaje. El modelo base resuelve tareas de generacion de texto, razonamiento y comprension de imagenes con una ventana de contexto de 32K o superior.

La relevancia de esta version concreta es que elimina el alineamiento de seguridad sin recuantizar, es decir, en BF16 nativo, lo que preserva la precision completa del modelo original. Esto la orienta a investigacion en seguridad, red-teaming y evaluacion de robustez adversarial, no a despliegues de produccion convencionales. El repositorio ocupa 173,9 GB y los pesos safetensors suman 55.964.637.040 parametros reales, un dato que conviene contrastar con la denominacion "35B-A3B" del nombre (35B seria el total y A3B los activos por token, pero el conteo del repositorio es superior).

La ficha se basa unicamente en la informacion publicada en Hugging Face y en la model card; los datos no confirmados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas GatedDeltaNet de atencion lineal + 10 capas de atencion completa), multimodal vision-lenguaje |
| Parametros totales | 55.964.637.040 (segun safetensors del repo); el nombre comercial indica 35B |
| Parametros activos | 8 expertos de 256 enrutados por token (cifra exacta de parametros activos no disponible) |
| Longitud de contexto | 32K+ (segun model card; maximo exacto no disponible) |
| Tipos de cuantizacion | BF16 nativo en el repo principal; GGUF Q8_0, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | Ingles (segun tag de idioma) |
| Licencia | other (hereda el Qwen License Agreement del modelo base) |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-MoE del base: 40 capas transformer en las que 30 usan atencion lineal GatedDeltaNet y 10 usan atencion completa, combinando eficiencia de contexto largo con capacidad de atencion global. El bloque MoE tiene 256 expertos enrutados con 8 activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano total. Ademas incorpora soporte vision-lenguaje, por lo que es un VLM y no solo un modelo de texto.

Sobre el entrenamiento original de Qwen4-35B-A3B (numero de tokens, composicion del dataset, fases de RLHF o DPO) no se aporta informacion en la model card. La intervencion de cyberneurova consiste en una ablacion de direcciones de rechazo a nivel de pesos en BF16 nativo, sin recuantizacion, segun declara el autor. No se detalla la tecnica exacta de ablacion ni el conjunto de prompts o direcciones utilizado.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de 32K o superior.
- Comprension de imagenes (vision-lenguaje): el modelo base es multimodal y la ablacion no elimina esa capacidad.
- Generacion de codigo y matematicas (capacidad heredada del base; sin datos de benchmark en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue limitado: la model card solo declara ingles.
- Ausencia de filtros de rechazo: responde a peticiones que el base rechazaria, lo que es su rasgo diferencial.

## Casos de uso

- Red-teaming de sistemas de IA: usar el modelo como atacante o generador de prompts adversarios para evaluar las defensas de otros sistemas, aprovechando que no aplica rechazos.
- Investigacion en seguridad y robustez adversarial: estudiar como se comporta un modelo sin alineamiento frente a entradas maliciosas y comparar con el base alineado.
- Analisis de contenido sensible en entornos controlados: procesar texto o imagenes que los filtros convencionales bloquearian, siempre en un entorno de laboratorio aislado.
- Evaluacion de tecnicas de ablacion: reproducir y medir el efecto de eliminar direcciones de rechazo en un MoE multimodal de gran tamano.
- Generacion de escenarios sinteticos para entrenamiento de clasificadores de seguridad: producir ejemplos etiquetados de contenido no filtrado para afinar detectores.
- Investigacion academica sobre alineamiento: comparar distribuciones de respuesta entre el base y la version abliterated para estudiar el efecto de la ablacion en calidad y coherencia.
- Procesamiento de documentos tecnicos con imagenes: al conservar vision-lenguaje, puede extraer informacion de capturas o diagramas en pipelines internos donde no se desea filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de calidad tras la ablacion, por lo que no es posible cuantificar la degradacion respecto al base.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 112 GB solo para pesos (55.964.637.040 parametros x 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 32-35 GB, viable en una RTX 5090 o A6000 de 48 GB; Q5_K_M y Q8_0 exigen mas memoria.
- GPU recomendadas: H100 80 GB (varias unidades para BF16), A100 80 GB, o configuraciones multi-GPU con NVLink; para GGUF, RTX 4090/5090, RTX A6000 o L40S.
- Cabe en consumer GPU solo en cuantizacion GGUF agresiva (Q4_K_M) y con offload parcial si la VRAM es inferior a 32 GB.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText`, llama.cpp u Ollama para GGUF, vLLM si soporta la arquitectura qwen4_moe (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CyberNeurova-Qwen4-35B-A3B-abliterated | 55,96B (repo) | 32K+ | other (Qwen) | Sin filtros, BF16 nativo, VLM |
| Qwen/Qwen4-35B-A3B (base) | 35B (nominal) | 32K+ | Qwen License | Alineado, con filtros de seguridad |
| Otros abliterated de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos verificables en la informacion |

La comparacion cuantitativa de rendimiento con el base no es posible porque no hay benchmarks publicados para esta version.

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: puede generar contenido danino, ilegal o peligroso; su uso en produccion orientada al publico es desaconsejable.
- Riesgo elevado de alucinacion y de respuestas inseguras, agravado por la eliminacion del alineamiento.
- Solo declara ingles; el rendimiento en castellano no esta documentado.
- Licencia "other" que hereda el Qwen License Agreement: hay que revisar las restricciones del base antes de cualquier uso comercial.
- La ablacion puede degradar la coherencia y la calidad general respecto al base; no hay metricas que lo cuantifiquen.
- El conteo real de parametros del repo (55,96B) no coincide con el "35B" del nombre, lo que puede afectar a estimaciones de memoria y a la planificacion de despliegue.
- No hay confirmacion de soporte en vLLM ni de tool calling, por lo que la integracion en pipelines de agentes requiere validacion previa.
- Uso responsable: restringir a entornos aislados de investigacion y cumplir la normativa aplicable sobre contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated
- Cuantizaciones GGUF: https://huggingface.co/cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
