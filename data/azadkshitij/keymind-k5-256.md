# AzadKshitij/keymind-k5-256

## Resumen

Keymind K5 256 es un modelo de lenguaje de nivel de carácter (character-level) entrenado desde cero para autocompletado de teclado en inglés en minúsculas. Lo desarrolla AzadKshitij y forma parte del proyecto de teclado [Keymind](https://github.com/AzadKshitij/Keymind), orientado a experimentos de sugerencias on-device. Con solo 6.831.104 parámetros en `float32`, es un `LlamaForCausalLM` de 8 capas, dimensión oculta 256 y una ventana de contexto de 256 símbolos sobre un vocabulario de 43 símbolos.

El modelo resuelve un problema muy acotado: predecir el siguiente símbolo o la continuación de una línea de texto para alimentar la lógica de sugerencias de un teclado. No es un modelo conversacional ni está ajustado por instrucciones: el proyecto aporta fuera del checkpoint el plegado de texto, los bloqueos de diccionario, las reglas de parada y la lógica de decisión del teclado.

Su relevancia radica en su tamaño extremadamente reducido (27,4 MB en F32 y 3,9 MB en Q4_0) y en que se publica con pesos en safetensors y GGUF cuantizados para llama.cpp, lo que permite ejecutarlo en dispositivos con recursos muy limitados. La licencia Apache-2.0 facilita su uso comercial y su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformer decoder-only), entrenado desde cero |
| Parametros totales | 6.831.104 (float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 símbolos |
| Tipos de cuantizacion | F32, Q8_0 y Q4_0 (con Q6_K en `output.weight`); publicados como GGUF |
| Idiomas soportados | inglés (minúsculas, alfabeto de 43 símbolos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint PyTorch) y GGUF (llama.cpp) |

Datos adicionales de arquitectura: 8 capas, hidden size 256, 8 cabezas de consulta y 8 de clave-valor con dimensión de cabeza 32, MLP de tamaño 768 con activación SiLU, RoPE con `rope_theta = 100.0`, RMSNorm con `eps = 1e-6` y embeddings de entrada/salida atados. El tokenizador es WordLevel, un símbolo por token, con decodificador Fuse y sin plantilla de chat.

## Arquitectura y entrenamiento

K5 es un transformer decoder-only con la forma de `LlamaForCausalLM`, inicializado aleatoriamente y entrenado desde cero sobre una mezcla de texto propia del proyecto, preprocesada para ajustarse al alfabeto de 43 símbolos. No procede de pesos de Meta Llama ni de otros modelos preentrenados. El vocabulario cubre los IDs 0 a 8 para tokens especiales (`<pad>`, `<s>`, `</s>`, `<c>`, `<f>`, `<g>`, `<n>`, `<h>`, `<unk>`) y los IDs 9 a 42 para espacio, apóstrofo, punto, coma, interrogación, exclamación, guion, el dígito `0` y las letras `a` a `z`.

El pipeline de entrenamiento aplica un plegado de entrada específico: elimina `<` y `>`, aplica NFKC, normaliza comillas y guiones tipográficos, convierte elipsis en tres puntos, aplica NFKD, elimina marcas combinantes, pasa a minúsculas, mapea todos los dígitos a `0`, colapsa espacios y sustituye cualquier carácter fuera del alfabeto por `<unk>`. El número de tokens de entrenamiento, la composición exacta del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. Los símbolos de control `<c>`, `<f>`, `<g>`, `<n>` y `<h>` permanecen en el vocabulario, pero el modelo no fue entrenado para usarlos.

## Capacidades

- Generación de texto a nivel de carácter: predice el siguiente símbolo o la continuación de una línea en inglés en minúsculas.
- Autocompletado y predicción de siguiente palabra orientados a teclados virtuales, con ventana de 256 símbolos.
- Funcionamiento determinista con decodificación greedy (`do_sample=False`, `--temp 0 --top-k 1`), adecuado para sugerencias estables.
- Soporte de cuantización GGUF para llama.cpp con tres niveles (F32, Q8_0 y Q4_0) que mantienen la misma distribución de siguiente token con deriva mínima.
- Plegado de texto integrado en el normalizador del tokenizador, replicando el preprocesado de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No dispone de plantilla de chat ni está ajustado por instrucciones.
- Capacidad multilingüe: únicamente inglés en minúsculas.

## Casos de uso

- Autocompletado en teclados móviles on-device: el modelo ocupa 3,9 MB en Q4_0 y predice la continuación de la línea actual con una ventana de 256 símbolos, lo que permite ejecutarlo en dispositivos sin GPU dedicada y sin conexión.
- Sugerencia de siguiente palabra en campos de búsqueda o formularios: con decodificación greedy y un vocabulario de 43 símbolos, genera continuaciones deterministas a partir del texto parcial introducido por el usuario.
- Prototipado de investigación en modelos de lenguaje a nivel de carácter: al ser un `LlamaForCausalLM` de 6,8 millones de parámetros entrenado desde cero, sirve como banco de pruebas de arquitecturas y tokenizadores en hardware modesto.
- Integración en pipelines de CI/CD para pruebas de regresión de inferencia: los GGUF F32, Q8_0 y Q4_0 permiten verificar paridad de distribuciones (KL media de 0,00025 en Q8_0 y 0,0099 en Q4_0 frente a F32) en cada versión del código.
- Aplicaciones de accesibilidad con teclados predictivos: el modelo puede alimentar la lógica de bloqueo de diccionario y reglas de parada del proyecto Keymind para reducir pulsaciones en usuarios con movilidad reducida.
- Experimentos de cuantización y despliegue en llama.cpp: los tres formatos publicados permiten medir el impacto de Q8_0 y Q4_0 en la tasa de cambios de argmax (0 y 1 cambios sobre 7 prompts, respectivamente) para calibrar despliegues en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F32 (27,4 MB de pesos más estados de atención y activaciones para 256 símbolos), aproximadamente 10 MB en Q8_0 y alrededor de 6 MB en Q4_0.
- GPU recomendadas: no requiere GPU; funciona en CPU con `torch 2.15.0+cpu` y `transformers 5.27.1`, según las pruebas del autor.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, e incluso iGPU) y en dispositivos móviles o embebidos por su tamaño.
- Opciones de despliegue: transformers (PyTorch), llama.cpp con `llama-completion`, y text-generation-inference por los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: el tamaño del repo es de 0,1 GB, coherente con los pesos F32 y los GGUF incluidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Keymind K5 256 | 6.831.104 | 256 símbolos | Apache-2.0 | Hugging Face, GGUF para llama.cpp |
| Meta Llama 3.2 1B | ~1.240 millones | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 0.5B | ~494 millones | 32.768 tokens | Apache-2.0 | Hugging Face |
| SmolLM2 135M | ~135 millones | 8.192 tokens | Apache-2.0 | Hugging Face |

K5 256 es dos órdenes de magnitud menor que los modelos de la tabla y opera a nivel de carácter con un vocabulario de 43 símbolos, frente a tokenizadores BPE de decenas de miles de entradas y ventanas de contexto de miles de tokens. Su ventaja es el tamaño y el despliegue en dispositivo; su desventaja es que no compite en tareas generales de lenguaje ni en razonamiento. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Modelo de nivel de carácter limitado a inglés en minúsculas; cualquier texto con mayúsculas, acentos, otros alfabetos o símbolos fuera del conjunto se pliega o se convierte en `<unk>`.
- Ventana de contexto de solo 256 símbolos; el tokenizador no trunca automáticamente y el llamante debe aplicar la ventana, recortando desde un límite de palabra.
- No es un modelo conversacional ni ajustado por instrucciones; no tiene plantilla de chat y no debe usarse para diálogo.
- Riesgo de alucinación y continuaciones incoherentes por su tamaño extremadamente reducido y por la ausencia de ajuste por instrucciones.
- Los símbolos de control `<c>`, `<f>`, `<g>`, `<n>` y `<h>` están en el vocabulario pero el modelo no fue entrenado para usarlos; el texto literal como `<c>` se pliega a `c`.
- Las comillas dobles se mapean a `<unk>` durante el plegado, lo que puede degradar las sugerencias en textos que las contengan.
- Los GGUF no incluyen diccionario, reglas de parada, plegado ni lógica de teclado; deben aportarse desde el proyecto Keymind o replicarse fuera del checkpoint.
- Licencia Apache-2.0: sin restricciones de uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- Para producción se recomienda usar Q8_0 o F32 cuando la paridad con el checkpoint PyTorch sea crítica; Q4_0 introduce mayor deriva (KL media de 0,0099 frente a F32).

## Enlaces

- Hugging Face: https://huggingface.co/AzadKshitij/keymind-k5-256
- Repositorio del proyecto Keymind: https://github.com/AzadKshitij/Keymind
- GGUF F32: https://huggingface.co/AzadKshitij/keymind-k5-256/blob/main/gguf/k5-256-f32.gguf
- GGUF Q8_0: https://huggingface.co/AzadKshitij/keymind-k5-256/blob/main/gguf/k5-256-Q8_0.gguf
- GGUF Q4_0: https://huggingface.co/AzadKshitij/keymind-k5-256/blob/main/gguf/k5-256-Q4_0.gguf
