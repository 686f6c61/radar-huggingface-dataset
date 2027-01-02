# maternion/SkyCUA-27B-GGUF

## Resumen

SkyCUA-27B es un modelo de vision-lenguaje orientado a agentes de uso de ordenador (computer-use, GUI agent) desarrollado por Accio-Lab. Predice acciones rutinarias sobre interfaces graficas en un unico forward pass y, para pasos dificiles, razona de forma explicita y devuelve un plan corto a la via rapida. Esta construido sobre el backbone Qwen3.8-27B e incluye, ademas del backbone y el tokenizer, cabezas de politica rapida y cabezas de accion (latent-slot, pointer y offset) especificas de su motor vLLM propio.

La ficha que nos ocupa, `maternion/SkyCUA-27B-GGUF`, no es un modelo completo sino la parte de LoRA del original convertida a GGUF en F16 (rank 64, alpha 128, 0,67 GB). Permite aplicar el adaptador con `--lora` sobre cualquier cuantizacion GGUF de Qwen3.8-27B junto con el `mmproj` correspondiente para entradas de imagen y capturas de pantalla, de modo que el modelo se comporta como un VLM conversacional con soporte de tool calling en llama.cpp.

Es relevante porque acerca un agente GUI de 27B a hardware de consumo mediante cuantizacion (UD, K-quant) sin perder los deltas de LoRA por redondeo, y porque separa claramente dos modos de ejecucion: el runtime oficial vLLM con politica rapida de un solo paso y el modo llama.cpp, que solo carga los adaptadores LoRA y pierde las cabezas de accion especializadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer base Qwen3.8-27B con adaptador LoRA (rank 64, alpha 128) para llama.cpp |
| Parametros totales | 27B en el backbone Qwen3.8 (segun el tag `qwen3.8` y el nombre del checkpoint); recuento no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador LoRA en F16; el backbone admitido en cuantizaciones UD y K-quant (p. ej. UD-Q4_K_M, UD-IQ4_XS) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA GGUF F16 para `--lora`; backbone en GGUF; `mmproj` en BF16/F16) |

## Arquitectura y entrenamiento

El modelo original SkyCUA-27B parte del backbone Qwen3.8-27B e incorpora un adaptador LoRA de rango 64 y alpha 128 entrenado para predecir acciones de interfaz. El checkpoint de `policy/model.safetensors` contiene 298 pares `lora_A`/`lora_B` (596 tensores) mas 63 tensores no-LoRA correspondientes a las cabezas de politica rapida y a las cabezas de latent-slot, pointer y offset. En este repo los 596 tensores LoRA se han convertido a F16 GGUF y se aplican en tiempo de ejecucion como matmuls `alpha/r * B @ A`, con escala automatica 2,0 sin necesidad de multiplicar manualmente los pesos.

En llama.cpp solo se cargan los pares LoRA sobre el backbone; las 63 cabezas no-LoRA quedan excluidas porque llama.cpp unicamente soporta tensores `.lora_a`/`.lora_b`. El comportamiento resultante es el de un VLM conversacional de chat/razonamiento que emite tool calls mediante `<tool_call>` / `<function=...>` de su plantilla de chat. Para el modo de politica rapida de un solo paso hay que usar el motor vLLM oficial de SkyCUA.

No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO para SkyCUA-27B.

## Capacidades

- Entrada de imagen y texto (pipeline `image-text-to-text`): analisis de capturas de pantalla y elementos de interfaz.
- Generacion de texto y razonamiento con modo thinking habilitado por defecto (`--reasoning off` para el modo instruct).
- Prediccion de acciones de GUI (clics, apertura de menus, navegacion) en un unico forward pass, en el runtime oficial vLLM de SkyCUA.
- Razonamiento explicito en pasos dificiles, devolviendo un plan corto a la via rapida.
- Tool calling / function calling mediante la plantilla de chat de Qwen (`<tool_call>`, `<function=...>`).
- Soporte de agentes y ejecucion multi-paso a traves del bucle de tool calls.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Modo conversacional VLM en llama.cpp sin las cabezas de accion especializadas de SkyCUA.

## Casos de uso

- Automatizacion de tareas de escritorio: el agente recibe capturas de pantalla y emite tool calls para abrir menus, rellenar formularios o navegar por aplicaciones, aprovechando el modo thinking para descomponer pasos ambiguos.
- Testing de interfaces GUI en CI: integrado en llama.cpp sobre un servidor con GPU, se usa para verificar que flujos criticos (p. ej. "abrir el menu de formato") siguen siendo alcanzables tras un cambio de UI, comparando las acciones previstas con las esperadas.
- Asistente de soporte tecnico visual: el modelo interpreta capturas del usuario y sugiere acciones concretas, usando el modo instruct sin razonamiento para respuestas de baja latencia.
- Agente de navegacion web supervisado: combinado con un harness que ejecuta las tool calls en un navegador headless, gestiona tareas de varios pasos (buscar, seleccionar, confirmar) con la opcion de thinking para decisiones delicadas.
- Prototipado con hardware de consumo: el adaptador LoRA F16 sobre un quant UD Q4_K_M o IQ4_XS de Qwen3.8-27B permite experimentar con un agente GUI de 27B en GPUs de 16 GB usando `--fit` y offload parcial (Vulkan, `-fit on -fitt 32`).
- Extraccion de informacion de pantallas: a partir de una captura, describe y localiza controles y campos de formulario; sirve como paso previo a pipelines de RPA que necesitan localizadores en lenguaje natural.
- Evaluacion comparativa de agentes GUI: la variante GGUF facilita correr el modelo en un entorno reproducible con llama.cpp para comparar el comportamiento conversacional frente al runtime oficial de SkyCUA sin depender de vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,67 GB (666.673.152 bytes) en F16 y se suma al backbone Qwen3.8-27B cuantizado; el total de VRAM depende de la cuantizacion elegida, dato no especificado en la informacion disponible.
- En GPU de 16 GB, la model card propone offload parcial con `-dev Vulkan1 -fit on -fitt 32` para cuantizaciones UD mayores, sin pasar `-ngl` simultaneamente.
- Para carga completa en GPU, la model card usa `-ngl 99 -fa on --jinja` como configuracion de ejemplo, sin indicar VRAM ni GPU concretas.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: llama.cpp (libreria declarada, con soporte de arquitectura `qwen35` en builds maestros recientes); para el modo de politica rapida, el motor vLLM oficial de SkyCUA (repositorio Accio-org/SkyCUA).
- Latencia y throughput estimados: no disponibles.
- Requisito de entorno para el runtime oficial: Linux, Python 3.12, `uv` y toolchain CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponible |
|---|---|---|---|---|
| SkyCUA-27B (Accio-Lab) | 27B (backbone Qwen3.8) | No disponible | Apache-2.0 | Hugging Face + vLLM oficial |
| maternion/SkyCUA-27B-GGUF | 27B + LoRA F16 (0,67 GB) | No disponible | Apache-2.0 | GGUF para llama.cpp |
| Qwen3.8-27B (unsloth GGUF) | 27B | No disponible | No disponible en la informacion | Backbone base sin adaptador SkyCUA |

No se dispone de datos comparativos de rendimiento con otros agentes GUI similares en la informacion proporcionada.

## Limitaciones y advertencias

- El repo contiene solo el adaptador LoRA; no incluye pesos del backbone ni el archivo `mmproj`, que debe descargarse por separado (BF16 o F16 segun el base model). El repo pesa 0,7 GB.
- En llama.cpp no se cargan las 63 cabezas no-LoRA de SkyCUA (politica rapida, latent-slot, pointer, offset). El comportamiento de un solo forward pass para acciones rutinarias no esta disponible en este entorno.
- Los planes de cuantizaciones UD fusionadas estan en trabajo (WIP) y no verificados en la model card.
- La escala del LoRA es automatica (alpha 128 / rank 64 = 2,0); multiplicar los pesos manualmente provoca doble escalado.
- La cuantizacion del backbone redondea los pesos base, mientras que los deltas LoRA se aplican en F16; no hay garantia de equivalencia numerica exacta con el modelo original en F32.
- Requiere un build reciente de llama.cpp con soporte de arquitectura `qwen35` (Qwen3.5/Qwen3.8).
- El idioma soportado declarado es unicamente ingles; el rendimiento en otros idiomas no esta documentado.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- La licencia Apache-2.0 permite uso comercial, siempre que se cumplan sus condiciones de atribucion; la model card no menciona restricciones adicionales.
- Es un repo con 0 descargas y 1 like en el momento de la consulta, lo que no indica su calidad pero si su novedad y falta de validacion comunitaria.
- La model card del adaptador indica que la seccion upstream de ejecucion local usa el runtime vLLM de SkyCUA, no llama.cpp; mezclar las dos configuraciones no funciona.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/SkyCUA-27B-GGUF
- Modelo base: https://huggingface.co/Accio-Lab/SkyCUA-27B
- Paper: https://arxiv.org/abs/2612.48821
- Codigo y runtime vLLM oficial: https://github.com/Accio-org/SkyCUA
- Backbone GGUF recomendado: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
