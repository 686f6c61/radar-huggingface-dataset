# ImposterOnline/Pyrex-8B-Uncensored-Mobile-GGUF

## Resumen

Pyrex-8B-Uncensored-Mobile-GGUF es una coleccion de cuantizaciones GGUF calibradas con `imatrix` del modelo base `ImposterOnline/Pyrex-8B-Instruct-Uncensored`, publicada por el usuario ImposterOnline. Su objetivo es ofrecer versiones de 3,02 GB a 4,22 GB pensadas para ejecutarse en telefonos Android e iOS mediante aplicaciones como PocketPal AI, Layla, ChatterUI, Ollama o `llama.cpp` en Termux.

El modelo deriva de una arquitectura tipo Qwen2 (segun las etiquetas del repositorio) con 7.615.616.512 parametros, formato conversacional ChatML y un enfoque "uncensored" sin ajuste de rechazo. La calibracion `imatrix` se realizo con 10 fragmentos y `n_ctx=512` sobre datos mixtos de codigo (`ise-uiuc/Magicoder-OSS-Instruct-75K`) y matematicas (`openai/gsm8k`), con el fin de preservar precision en cuantizaciones de 2 a 4 bits.

Es relevante porque demuestra un flujo de cuantizacion especifico para dispositivos moviles con memoria limitada (4-8 GB de RAM), ofreciendo cuatro niveles de compresion medidos y ajustes recomendados de contexto y temperatura para cada perfil de dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (segun etiquetas del repositorio; detalles de capas y atencion no disponibles) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens recomendado en telefonos de 6 GB; 8192 en telefonos de 8 GB o mas |
| Tipos de cuantizacion | IQ4_XS (4,22 GB), Q3_K_M (3,81 GB), IQ3_XS (3,35 GB), Q2_K (3,02 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (calibrado con `imatrix`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `ImposterOnline/Pyrex-8B-Instruct-Uncensored`, que a su vez se etiqueta como Qwen2 en el repositorio. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (GQA, MHA) ni datos de preentrenamiento del modelo original en la informacion proporcionada.

El proceso de cuantizacion emplea `llama-imatrix` con 10 fragmentos y una longitud de contexto de calibracion de 512 tokens, usando una mezcla de datos de codigo (`ise-uiuc/Magicoder-OSS-Instruct-75K`) y matematicas (`openai/gsm8k`) en formato ChatML. Este calibrado busca minimizar la perdida de calidad en precisiones bajas (2-4 bits), algo critico para despliegues moviles. El modelo base se describe como "uncensored", sin ajuste de rechazo, lo que implica que conserva el comportamiento del modelo original sin filtros de negativa.

El autor menciona un proyecto hermano, `ImposterOnline/Pyrex-8B-Looped-MoE-Uncensored`, un adaptador Looped-MoE de 127,81 MB con 128 expertos y Sparse-MoLoRA de profundidad recurrente, que reporta 80,0 % en HumanEval a 10,6 tok/s en una T4. Este dato corresponde al modelo hermano, no a esta cuantizacion GGUF.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Razonamiento y resolucion de problemas matematicos (calibrado con GSM8K).
- Generacion de codigo en varios lenguajes (calibrado con Magicoder-OSS-Instruct).
- Comportamiento "uncensored": sin ajuste de rechazo, responde a solicitudes que otros modelos filtrarian.
- Soporte de conversaciones multi-turno mediante plantilla ChatML con tokens `<|im_start|>` y `<|im_end|>`.
- Ejecucion local en dispositivos moviles mediante `llama.cpp` y aplicaciones compatibles con GGUF.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.

## Casos de uso

- Asistencia de programacion en movilidad: el modelo puede generar funciones y fragmentos de codigo (por ejemplo, una funcion Python para comprobar si un numero es primo) directamente en un telefono con 6-8 GB de RAM, usando la cuantizacion Q3_K_M o IQ4_XS con temperatura 0,2.
- Resolucion de problemas matematicos paso a paso: la calibracion con GSM8K favorece el razonamiento aritmetico en cuantizaciones bajas, adecuado para tutoria o calculo rapido sin conexion.
- Chat conversacional sin censura en entornos personales: con temperatura 0,7 y contexto de 4096 tokens, el modelo sirve para conversaciones generales en aplicaciones como PocketPal AI o ChatterUI.
- Pruebas de concepto de IA en el borde: desarrolladores que quieran validar pipelines de inferencia local en Android o iOS pueden usar la cuantizacion Q2_K (3,02 GB) en dispositivos de 4-6 GB de RAM.
- Integracion en flujos de automatizacion via Ollama: al ser un GGUF compatible con Ollama, puede desplegarse en un portatil o mini-PC para tareas de generacion de texto y codigo de baja latencia.
- Educacion y experimentacion con modelos "uncensored": investigadores que estudien el efecto de la calibracion `imatrix` en precisiones bajas pueden comparar las cuatro cuantizaciones publicadas.
- Uso en entornos sin conectividad: al ejecutarse completamente en local con `llama.cpp`, es adecuado para escenarios offline donde no se puede enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo Pyrex-8B-Uncensored-Mobile-GGUF en la informacion disponible. El unico dato de rendimiento mencionado en la model card corresponde al modelo hermano `Pyrex-8B-Looped-MoE-Uncensored` (80,0 % en HumanEval a 10,6 tok/s en una T4), que no es esta cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 3,02 GB (Q2_K) y 4,22 GB (IQ4_XS) de pesos, mas overhead de contexto y runtime; se recomienda al menos 1-2 GB adicionales de RAM.
- Perfiles recomendados por el autor:
  - IQ4_XS (4,22 GB): telefonos y portatiles con 8 GB o mas de RAM.
  - Q3_K_M (3,81 GB): telefonos con 6-8 GB de RAM.
  - IQ3_XS (3,35 GB): telefonos con 6 GB de RAM.
  - Q2_K (3,02 GB): telefonos con 4-6 GB de RAM.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU movil y a GPU integradas. En escritorio podria ejecutarse en cualquier GPU consumer con 6 GB o mas de VRAM, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM usando las cuantizaciones mas bajas; no se aportan mediciones.
- Opciones de despliegue: `llama.cpp` (CLI y Termux), Ollama, PocketPal AI, Layla, ChatterUI.
- Latencia y throughput: no disponibles para esta cuantizacion. El autor solo reporta 10,6 tok/s en T4 para el modelo hermano Looped-MoE.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es un Qwen2 de aproximadamente 7,6 B parametros, categoria en la que existen alternativas como Qwen2.5-7B-Instruct o Llama-3.1-8B-Instruct, pero no se han aportado datos que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pyrex-8B-Uncensored-Mobile-GGUF | 7,6 B | 4096-8192 (recomendado) | MIT | GGUF en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta etiquetado como "uncensored" y no tiene ajuste de rechazo: puede generar contenido sensible, ofensivo o inseguro sin filtros, lo que exige supervision humana en produccion.
- Riesgo de alucinacion inherente a modelos de 7-8 B, especialmente en cuantizaciones Q2_K e IQ3_XS donde la perdida de precision es mayor.
- Soporte exclusivo de ingles segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto recomendada es de 4096-8192 tokens, inferior a la de modelos actuales de 32K o mas; no se especifica la longitud maxima real del modelo base.
- Las cuantizaciones de 2-3 bits pueden degradar tareas de codigo y matematicas pese a la calibracion `imatrix`.
- La licencia MIT permite uso comercial, pero el caracter "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado.
- No hay evidencia publicada de soporte de tool calling, agentes o razonamiento multi-paso; no debe asumirse en pipelines que lo requieran.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ImposterOnline/Pyrex-8B-Uncensored-Mobile-GGUF
- Modelo base: https://huggingface.co/ImposterOnline/Pyrex-8B-Instruct-Uncensored
- Modelo hermano Looped-MoE: https://huggingface.co/ImposterOnline/Pyrex-8B-Looped-MoE-Uncensored
- Dataset de calibracion de codigo: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset de calibracion de matematicas: https://huggingface.co/datasets/openai/gsm8k
