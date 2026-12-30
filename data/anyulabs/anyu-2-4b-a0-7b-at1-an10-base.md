# AnyuLabs/Anyu-2.4B-A0.7B-AT1-an10-Base

## Resumen

Anyu-2.4B-A0.7B-AT1-an10-Base es un modelo base preentrenado desde cero por AnyuLabs sobre la arquitectura "spine" denominada `an_10`. Combina pesos ternarios nativos de un trit (`AT1`, con valores `{-1, 0, +1}`) en las proyecciones lineales, un diseno Mixture-of-Experts (MoE) jerarquico aislando identidades, y un tokenizador propio `SuperBPE-64K` de 65.536 tokens. Con 2,41 mil millones de parametros totales y 0,71 mil millones activos por token, el modelo esta pensado para inferencia en CPU con requisitos de memoria muy reducidos.

El checkpoint es un "base seed" crudo: 33.200 pasos de entrenamiento y 2,18 mil millones de tokens vistos, sin plantilla de chat, sin alineamiento de instrucciones ni alineamiento de seguridad. Se publica como referencia arquitectonica abierta y punto de partida para post-entrenamiento sobre el ecosistema `an_10` y la herramienta `anyu-forge`, cuya ventana de contexto es de solo 2.048 tokens.

Su relevancia actual reside en el diseno de precision ternaria nativa (sin cuantizacion post-hoc) empaquetada en formatos sin perdida (Safetensors `TQ2` y GGUF `GGML_TYPE_TQ1_0`), que permite distribuir el modelo completo en 752,45 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con spine compartido y MoE jerarquico aislado de 3 niveles; 24 capas, `d_model = 1536`, SwiGLU `d_ff = 3072` |
| Parametros totales | 2.409.202.656 (2,41B con embeddings atados; 2,31B sin embeddings) |
| Parametros activos | 0,71B (706.414.968: 591,80M spine + 113,25M MoE activo + 1,36M routers) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Pesos ternarios nativos AT1 de 1 trit entrenados sin cuantizacion post-hoc; `TQ2` (4 trits/byte) y `AT1` (5 trits/byte, 1,60 bpw) en Safetensors; `GGML_TYPE_TQ1_0` (1,6875 bpw) en GGUF v3 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Anyu Open 1.0 (`license_name: anyu-open-1.0`, `license: other`) |
| Formato de pesos | Safetensors modular (spine + arboles de identidad independientes) y GGUF v3 |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Atencion | Grouped-Query Attention: 12 cabezas de consulta, 4 cabezas KV, `d_head = 128`, RoPE con `theta = 10000` |
| Normalizacion | SubLN + RMSNorm (`eps = 1e-6`) |
| Precision de embeddings y routers | `BF16` para embeddings atados, normas y proyecciones de router (`w_id`, `w_macro`, `w_micro`); `FP32` para sesgos y escalas por tensor |
| Estructura MoE | 4 identidades aisladas (`_general_2026`, `_cold_enwiki_fallback`, `id_002`, `id_003`), 4 dominios macro por identidad, 8 micro-expertos por dominio (`128` por capa, `3.072` en total, `d_micro = 128`) |
| Enrutado | Sigmoid jerarquico con media exponencial: `top_k_identities = 1`, `top_k_domains = 2`, `top_k_micro = 8` entre 16 candidatos |
| Tokenizador | SuperBPE-64K en 2 etapas, `65.536` tokens en `uint16`, `656` tokens especiales de control reservados (`64880..65535`) |
| Entrenamiento | 33.200 pasos, 2,18B tokens vistos |
| Arquitectura de computo | NVIDIA Blackwell |
| Tamano del paquete en disco | 752,45 MiB (0,735 GiB) |
| Libreria | anyu-forge v1.0.1 (`hf_compat`) |

## Arquitectura y entrenamiento

El modelo emplea un transformer de 24 capas con atencion GQA sobre un "spine" compartido y un MoE jerarquico bajo el. Todas las proyecciones lineales de atencion y feed-forward se entrena nativamente en ternario `{-1, 0, +1}` (entropia teorica `log2(3) ≈ 1,58 bits/peso`), sin acantilado de cuantizacion por no derivar de pesos densos FP16/BF16. Embeddings atados, SubLN/RMSNorm y proyecciones de router permanecen en `BF16`, con sesgos y escalas `FP32` para estabilidad numerica.

El MoE organiza el enrutado en tres niveles: cada identidad aislada posee 32 micro-expertos no compartidos por capa (768 layer-experts en total) y sus propios tensores de router en ficheros independientes (`identities/<nombre>/identity_ternary.safetensors`), lo que permite modularidad y fallback. La ranura `_cold_enwiki_fallback` esta reservada estructuralmente como arbol de identidad encyclopedica. El tokenizador `SuperBPE-64K` limita la fusion en cuatro muros de pre-tokenizacion (digitos ASCII individuales, puntuacion aislada, caracteres CJK aislados y 656 tokens especiales reservados) y una segunda etapa de 12.288 merges cross-space, con una reduccion del 9,33 % en tokens sobre el corpus de evaluacion (3.881 a 4.280 bytes/token; media del mix de entrenamiento 3.076 bytes/token). No hubo RLHF, DPO ni alineamiento posterior: es un base puro de continuacion de texto.

## Capacidades

- Generacion de texto y continuacion de secuencia en ingles y chino, sin alineamiento de chat ni instrucciones.
- Razonamiento basico implicitamente como base de continuacion; no hay modo "thinking" declarado.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Inferencia pura en CPU sin GPU mediante el loader numPy de referencia `anyu-forge`.
- Seleccion condicional de identidad via MoE jerarquico con fallback encyclopedico.
- No se declara vision, audio ni modalidad adicional.

## Casos de uso

- Investigacion arquitectonica sobre cuantizacion ternaria nativa: el modelo permite estudiar el entrenamiento nativo en `{-1, 0, +1}` sin cuantizacion post-hoc, comparando con modelos densos de tamano equivalente. Es adecuado por su paquete de 752 MiB y su loader de referencia en NumPy.
- Prototipado de modelos MoE con identidades aisladas: los arboles de identidad separados (`id_002`, `id_003`, `_cold_enwiki_fallback`) permiten experimentar con conmutacion de expertos y con politicas de enrutado sigmoid jerarquico.
- Punto de partida para post-entrenamiento (SFT, DPO): al ser un base raw sin alineamiento, es util como inicializacion para fine-tuning en ingles o chino, aunque la ventana de 2.048 tokens limita tareas de contexto largo.
- Despliegue en entornos sin GPU: con `0.71B` parametros activos y formato `GGML_TYPE_TQ1_0` (1,6875 bpw), el modelo puede ejecutarse en CPU para pruebas de continuacion de texto, generacion de borradores o demostraciones didacticas.
- Evaluacion de tokenizadores `SuperBPE-64K`: permite validar el impacto del 9,33 % de reduccion de tokens en tareas de procesamiento de texto multilingue (ingles/chino) y en el coste de inferencia.
- Experimentos de fallback encyclopedico: el arbol `_cold_enwiki_fallback` esta reservado para probar mecanismos de derivacion a conocimiento factual aislado dentro del MoE.
- Educacion e investigacion en inferencia de bajo coste: util para explicar bitlinear, trits y empaquetado `TQ2`/`GGML_TYPE_TQ1_0` en una asignatura o laboratorio con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se dispone de cifra de VRAM para GPU; el paquete completo en disco pesa 752,45 MiB (0,735 GiB) en formato modular Safetensors. Para inferencia en CPU se puede usar el loader NumPy de `anyu-forge`, con huella de memoria no especificada.
- GPU recomendadas: no disponibles para este checkpoint; la arquitectura de computo indicada es NVIDIA Blackwell.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano (0,71B activos, 1,60 bpw en `TQ2`), el modelo esta disenado para inferencia en CPU, lo que sugiere que cabria en GPUs de consumo, aunque no se confirma con datos.
- Opciones de despliegue: loader de referencia NumPy `anyu-forge` (v1.0.1, `hf_compat`), formato `GGUF v3` (`GGML_TYPE_TQ1_0`) y Safetensors modular (`TQ2`/`AT1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria o tamano con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Checkpoint base crudo: sin plantilla de chat, sin alineamiento de instrucciones y sin alineamiento de seguridad. No debe usarse como asistente sin post-entrenamiento.
- Cobertura encyclopedica minima: el propio autor lo advierte; el fallback encyclopedico `_cold_enwiki_fallback` esta reservado, pero el modelo no garantiza conocimiento factual.
- Ventana de contexto muy corta: 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion alto por ser un modelo pequeno y base, sin datos de benchmarks que cuantifiquen su fiabilidad.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al entrenarse con 2,18B tokens y sin alineamiento, pueden aparecer sesgos del corpus no mitigados.
- Licencia `anyu-open-1.0` con `license: other`: no se confirman las condiciones de uso comercial en la informacion proporcionada; debe revisarse el fichero `LICENSE-ANYU-OPEN-1.0.txt` antes de uso en produccion.
- Un solo nivel de precision (AT1 ternario) sin re-cuantizacion con perdida; cualquier integracion debe respetar los formatos `TQ2`/`AT1`/`GGML_TYPE_TQ1_0` y sus escalas.
- 33.200 pasos y 2,18B tokens vistos: presupuesto de entrenamiento muy reducido, lo que limita rendimiento frente a modelos de su escala completamente entrenados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnyuLabs/Anyu-2.4B-A0.7B-AT1-an10-Base
- Licencia Anyu Open 1.0: https://huggingface.co/AnyuLabs/Anyu-2.4B-A0.7B-AT1-an10-Base/blob/main/LICENSE-ANYU-OPEN-1.0.txt
- README en chino: https://huggingface.co/AnyuLabs/Anyu-2.4B-A0.7B-AT1-an10-Base/README_ZH.md
