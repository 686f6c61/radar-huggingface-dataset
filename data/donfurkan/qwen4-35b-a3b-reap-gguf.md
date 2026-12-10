# DonFurkan/Qwen4-35B-A3B-REAP-GGUF

## Resumen

DonFurkan/Qwen4-35B-A3B-REAP-GGUF es una publicacion de pesos en formato GGUF derivada de un supuesto modelo Qwen4 con arquitectura MoE (35B parametros totales, 3B activos segun el nombre) y sometida a un proceso de poda denominado REAP (Router-weighted Expert Activation Pruning, por sus siglas en ingles). El autor del repositorio es DonFurkan, un usuario independiente, no el equipo de Qwen/Alibaba. El dato real de parametros reportado por los safetensors del repo es de 22.958.011.520 (aproximadamente 23B), lo que no coincide con los 35B que sugiere el nombre, una discrepancia que conviene tener en cuenta.

El modelo se distribuye unicamente como cuantizaciones GGUF, lo que lo hace apto para inferencia en llama.cpp y entornos compatibles con endpoints, pero no se acompanan pesos originales en safetensors ni model card detallada. La informacion publica disponible es muy limitada: no hay licencia declarada, no se especifican idiomas, no hay pipeline definido y el repositorio registra una unica descarga y cero likes en el momento de la consulta.

Por tanto, esta ficha se limita a documentar lo que puede verificarse en los metadatos del repositorio. Cualquier dato sobre entrenamiento, benchmarks o capacidades concretas debe considerarse no disponible y no debe inferirse del nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A3B del nombre); detalles no disponibles |
| Parametros totales | 22.958.011.520 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | 3B (inferido del sufijo A3B); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples quants, no detallados en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El nombre del repositorio indica una arquitectura Mixture of Experts con 35B parametros totales y 3B activos, aunque el recuento real de parametros en los safetensors del repo es de aproximadamente 23B. Esta discrepancia puede deberse a que el proceso REAP elimina expertos y reduce el total de parametros respecto al modelo base original, o a un etiquetado impreciso del autor. No hay informacion publica que permita resolver la ambiguedad.

REAP es una tecnica de poda de expertos guiada por la activacion ponderada por el router: se eliminan expertos poco utilizados en funcion de su contribucion media a la salida, reduciendo el tamano del modelo con una perdida de calidad acotada. No se dispone de datos sobre el modelo base exacto, el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: la unica etiqueta funcional declarada es "conversational".
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el formato GGUF puede servirse en infraestructuras compatibles con la API de endpoints.
- Razonamiento, codigo, matematicas, vision, audio, tool calling o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.

## Casos de uso

- Despliegue local en llama.cpp: al estar en GGUF, puede cargarse en llama.cpp para experimentacion en estaciones de trabajo, aunque la falta de model card obliga a validar el comportamiento antes de cualquier uso real.
- Pruebas de poda de expertos: util para investigadores que quieran reproducir o evaluar el efecto de REAP comparando este modelo con el base original.
- Prototipado de chatbots: la etiqueta conversacional permite probar dialogos multi-turno en entornos de desarrollo, sin garantias de calidad en produccion.
- Evaluacion comparativa de cuantizaciones: el repo GGUF permite medir degradacion entre distintos niveles de quant sobre un mismo modelo podado.
- Investigacion sobre discrepancias de parametros: el caso es un ejemplo practico de como verificar el recuento real de pesos frente al nombre comercial del modelo.
- Servido via endpoints compatibles: para entornos que ya usan APIs tipo OpenAI y quieren probar un modelo GGUF alternativo sin cambiar la integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con aproximadamente 23B parametros, un quant Q4_K_M ronda los 13-14 GB; Q8_0 se acerca a 24 GB; FP16 requeriria unos 46 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 y Q8; A100 40/80 GB o H100 para precisiones mayores.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones de 4 a 8 bits; en GPUs de 12 GB solo con quants agresivos (Q2/Q3) y posible perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion verificable sobre el modelo base Qwen4 ni sobre alternativas MoE podadas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio de autor independiente: no es una publicacion oficial de Qwen/Alibaba; la trazabilidad del modelo base no esta documentada.
- Discrepancia de parametros: el nombre indica 35B pero los safetensors reportan unos 23B; conviene verificar antes de planificar recursos.
- Licencia no declarada: no hay garantia de uso comercial; es imprescindible contactar con el autor o localizar la licencia del modelo base antes de produccion.
- Sin model card: no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado en este caso.
- Idiomas y contexto desconocidos: no se puede garantizar soporte multilingue ni una ventana de contexto concreta.
- Poda REAP: la eliminacion de expertos puede degradar tareas especializadas; se recomienda evaluar por tarea antes de desplegar.
- Madurez: una descarga y cero likes en el momento de la consulta indican ausencia de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DonFurkan/Qwen4-35B-A3B-REAP-GGUF
