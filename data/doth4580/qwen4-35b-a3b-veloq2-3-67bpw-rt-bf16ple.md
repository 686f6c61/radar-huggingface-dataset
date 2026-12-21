# doth4580/Qwen4-35B-A3B-VeloQ2-3.67bpw-rt-bf16ple

## Resumen

Qwen4-35B-A3B-VeloQ2-3.67bpw-rt-bf16ple es un empaquetado de cuantizacion de terceros sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario doth4580. El modelo base es un MoE hibrido de aproximadamente 35.000 millones de parametros con 3.000 millones activos por token, que combina 30 capas GDN con 10 capas QSA, conexiones hiper-paralelas de 4 flujos, una tabla PLE/Engram de 128 dimensiones, un ViT de vision de 27 capas y una cabeza MTP nativa. El pack cuantizado reduce los pesos enrutados del MoE a una tasa media de 3,7108 bits por peso mediante trellis Asym-TFQ5 con asignacion variable por experto (perfil qwen4-rtaq-3.67), manteniendo intacto en BF16 el nucleo denso, la espina dorsal, el ViT y la tabla PLE.

El resultado es un paquete de 66,0 GB de repositorio (frente a los 105,85 GiB del BF16 original) que, segun el autor, alcanza 70,75 puntos en Werkbank 0.4.0 (41/57 resueltos, 100 % en multi-turno, solo 2 cortes por limite de 65K), 26,21 dB de SNR ponderada por Hessiano y 79,4 tok/s en decodificacion de un solo Spark con unos 46,2 GiB de RAM en tiempo de ejecucion. Es relevante para quienes necesitan desplegar un MoE de 35B con contexto de hasta 1M tokens en hardware Blackwell de gama de escritorio o en nodos GB10, sacrificando calidad controlada a cambio de una huella de memoria notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 30 capas GDN + 10 capas QSA, 4-Stream Hyper-Connection, PLE/Engram, ViT de 27 capas, MTP.0 nativo |
| Parametros totales | 35B (modelo base); recuento sin verificar en el pack |
| Parametros activos | 3B (A3B, top-8 sobre 256 expertos) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | RTAQ variable 3,0-5,0 bpw, Asym-TFQ5, CMPQ, JointQ, GHA, INT8_g128, bf12, NVFP4 (variantes hermanas) |
| Idiomas soportados | en, zh, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; contenedores binarios TFP5 v5 (.tffp5) y tablas PWV5 v5 |

## Arquitectura y entrenamiento

El modelo base combina atencion lineal GDN (30 capas) con atencion QSA (10 capas) en un diseno hibrido, con conexiones hiper-paralelas de 4 flujos y una tabla PLE/Engram de 128 dimensiones que actua como memoria n-gram. La capa MoE consta de 256 expertos con enrutamiento top-8 y activacion SwiGLU. El modelo incorpora vision mediante un ViT de 27 capas y una cabeza MTP.0 nativa para decodificacion especulativa sin descargar un drafter externo.

El pack VeloQ2 aplica cuantizacion trellis de 16 bits con desplazamiento de bits sobre las 31.488 matrices SwiGLU enrutadas, distribuidas en 41 contenedores TFP5 v5 (768 tensores cada uno). La asignacion de tasa por experto es variable: 3.357 expertos (31,98 %) en 3,33 bpw, 2.559 (24,38 %) en 3,67 bpw, 4.413 (42,04 %) en 4,00 bpw y 167 expertos (1,59 %) en 4,33 bpw, estos ultimos protegidos por ser criticos para la terminacion de las etiquetas think (id 248069). Las capas frontera L00, L01, L38 y L39 junto con MTP.0 mantienen un suelo de 4,0052 bpw. La calibracion se realizo con qwen4_calib_v2_512x1024.npy y se aplican CMPQ (lambda 0,05) para eliminar deriva en capas tardias, JointQ con 99,90 % de aceptacion media y GHA. El nucleo denso (1.253 tensores no MoE) permanece en BF16 en disco y se empaqueta en tiempo de ejecucion a INT8_g128, dejando lm_head, la capa 1 .ple y mtp.fc_* en bf12 sin perdida.

## Capacidades

- Generacion de texto, razonamiento y codigo en ingles y chino.
- Capacidad multimodal de imagen a texto mediante el ViT de 27 capas integrado.
- Modo de razonamiento con etiquetas think y terminacion protegida en cuantizacion.
- Soporte de tool calling y function calling segun el modelo base (no detallado en la model card).
- Razonamiento multi-paso y uso en agentes, con contexto de hasta 1M tokens.
- Decodificacion especulativa nativa mediante MTP.0 y drafters externos DWarp-v2 o Dflash2.
- Capacidades multilingues limitadas a ingles, chino y codigo.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 1M tokens permiten mantener historial extenso sin truncar; el pack cabe en unos 46,2 GiB de RAM, viable en un nodo GB10.
- Generacion de codigo en produccion: el modelo soporta codigo en ingles y chino; con tool calling puede integrarse en pipelines de CI/CD para revision y generacion asistida.
- Analisis de documentos largos con imagenes: la combinacion ViT + contexto 1M permite procesar informes extensos con figuras y extraer conclusiones estructuradas.
- Despliegue en estaciones de trabajo Blackwell: la cuantizacion 3,67 bpw permite ejecutar el MoE en GPUs RTX Blackwell o GB10 con decodificacion a 79,4 tok/s, adecuado para asistentes locales interactivos.
- Agentes autonomos multi-paso: el razonamiento con etiquetas think protegidas y el contexto largo facilitan tareas de planificacion con muchas iteraciones.
- Investigacion en cuantizacion: el pack documenta tasas por experto, SNR Hessiana y perfiles RTAQ, util como referencia reproducible para estudios de compresion de MoE.
- Traduccion tecnica EN-ZH: los idiomas soportados cubren ingles, chino y codigo, adecuado para documentacion tecnica bilingue.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Werkbank 0.4.0 (full-v2, T=1.0, top_p=0.95, top_k=20) | 70,75 (41/57 resueltos) |
| Multi-turno | 100,0 % |
| Cortes por limite 65K | 2 (el mas bajo de la campana de 11 olas) |
| SNR ponderada por Hessiano (H_SNR) media | 26,21 dB |
| Decodificacion en un Spark | 79,4 tok/s |
| RAM de pesos en ejecucion | ~46,2 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM de pesos en tiempo de ejecucion: ~46,2 GiB con --dense-dtype auto (INT8_g128 denso + bf12 PLE, capa 1 .ple y lm_head).
- Disco: 66,0 GB de repositorio; 40,82 GiB de PLE/Engram en disco que se empaquetan a 28,65 GiB en RAM.
- GPU recomendadas: Blackwell GB10 (Spark) para el rendimiento medido; RTX Blackwell para variantes de menor huella.
- Cabe en consumer GPU: si, en GPUs Blackwell con al menos ~48 GiB disponibles; las variantes hermanas de 4,00 bpw (~29,4 GiB RAM) y 4,50 bpw (~49,3 GiB RAM) amplian el rango.
- Opciones de despliegue: runtime custom con contenedores TFP5/PWV5; el modelo base puede servirse con vLLM o llama.cpp si se dispone de pesos compatibles, no confirmado para este pack.
- Latencia y throughput: 79,4 tok/s en decodificacion de un solo Spark con MTP.0 nativo o drafter DWarp-v2 NVFP4 (448 MiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Huella |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VeloQ2-3.67bpw-rt-bf16ple | 35B / 3B activos | 1M | 70,75 Werkbank, 26,21 dB H_SNR | apache-2.0 | 66,0 GB disco, ~46,2 GiB RAM |
| Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple | 35B / 3B activos | 1M | 77,51 Werkbank (44/57) | apache-2.0 | 64,59 GiB disco, ~49,3 GiB RAM |
| Qwen4-35B-A3B-VeloQ2-4.00bpw | 35B / 3B activos | 1M | 72,45 Werkbank, 100 % coding | apache-2.0 | 32,49 GiB disco, ~29,4 GiB RAM |
| Qwen4-35B-A3B-VeloQ1-2.26bpw | 35B / 3B activos | 1M | no disponible | apache-2.0 | 24,84 GiB disco |

## Limitaciones y advertencias

- El pack es una cuantizacion de terceros (doth4580), no oficial de Qwen; la calidad depende de la calibracion y del runtime custom.
- La cuantizacion a 3,67 bpw introduce perdida frente al BF16 original; el propio autor reporta 70,75 frente a 77,51 del pack de 4,50 bpw.
- El recuento de parametros del pack no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Idiomas limitados a ingles, chino y codigo; no se garantiza rendimiento en castellano.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la model card.
- Requiere runtime custom para contenedores TFP5/PWV5; no es compatible directamente con vLLM, llama.cpp u Ollama sin conversion.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- El contexto de 1M tokens puede degradar la calidad en extremos; el autor reporta 2 cortes por limite de 65K en la campana de evaluacion.
- La model card esta truncada en la informacion disponible; faltan detalles de calibracion y evaluacion completos.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-3.67bpw-rt-bf16ple
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano 4.50bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple
- Pack hermano 4.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.00bpw
- Pack VeloQ1 2.26bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw
- Drafter DWarp-v2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Drafter DWarp-v2 BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Drafter Dflash2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Paper GHA: arXiv:2612.01389
- Paper adicional: arXiv:2612.02036
- Paper adicional: arXiv:2611.22019
