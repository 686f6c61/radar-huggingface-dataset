# ahrazzle/Dory-2.0-4B-CrystalSpec-W4A16-Prototype

## Resumen

Dory 2.0 4B CrystalSpec W4A16 Prototype es una version cuantizada del modelo Dory 2.0 4B de NVIDIA (Nemotron Labs), publicada por el usuario ahrazzle en Hugging Face. Se trata de un modelo de generacion de texto de arquitectura hibrida que combina atencion con capas Gated DeltaProduct, un bloque compartido de 24 capas que se ejecuta cuatro veces por token (loop count configurable via `num_loops`). El objetivo del autor es facilitar la investigacion sobre modelos con bucles recurrentes ejecutables en una unica GPU de consumo.

La cuantizacion W4A16 almacena 158 modulos lineales en 4 bits y 74 modulos en 8 bits (incluidas las embeddings y la cabeza de salida), manteniendo activaciones en BF16. Diez proyecciones squared-ReLU con activaciones particularmente grandes se conservan en 8 bits por su mayor sensibilidad al error de cuantizacion. Incluye un sidecar opcional MTP-4 (multi-token prediction con cuatro cabezas) para decodificacion especulativa que reduce el numero de pasos completos del modelo.

El lanzamiento es relevante porque demuestra que un modelo de este tipo cabe en 8 GiB de VRAM en una RTX 3080 Laptop, con un throughput de 57,58 tok/s en decodificacion y una degradacion de perplejidad minima (razon 0,9696x-1,0070x frente al base BF16). Se trata, sin embargo, de un prototipo de investigacion con 0 descargas y sin validacion de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion + Gated DeltaProduct (recurrente), bloque compartido de 24 capas ejecutado 4 veces por token |
| Parametros totales | 1.876.214.080 (metadatos Hub); 8,23 GB en pesos BF16 base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16 mixta: 158 modulos en 4 bits, 74 modulos en 8 bits; activaciones BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (3.049.876.280 bytes, 2,8403 GiB) |

## Arquitectura y entrenamiento

Dory 2.0 combina mecanismos de atencion con capas Gated DeltaProduct, que actualizan un estado recurrente a medida que llega cada token. El bloque de 24 capas es compartido y se ejecuta cuatro veces por token (loop count por defecto). Los pesos liberados fusionan una adaptacion entrenada con distintos numeros de bucles antes de la cuantizacion, lo que permite variar `num_loops` en inferencia.

La cuantizacion es sensible al error: se calcula una estimacion local de sensibilidad por capa y se asignan 4 o 8 bits en funcion de ella. Las proyecciones squared-ReLU con activaciones de gran magnitud se mantienen en 8 bits. Ademas, el release incluye un sidecar MTP-4 de cuatro cabezas (19.170.192 bytes) que predice varios tokens futuros a partir del estado oculto actual para acelerar la decodificacion mediante verificacion especulativa. Este sidecar es opcional y el ejemplo de Transformers no lo utiliza.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico basico y resolucion de problemas paso a paso (el ejemplo oficial resuelve una ecuacion lineal).
- Generacion de codigo y prosa.
- Modo de bucle configurable (`num_loops`) que intercambia latencia por calidad.
- Decodificacion especulativa opcional con sidecar MTP-4 para reducir pasos del modelo.
- Soporte de `trust_remote_code` con implementacion de modelo empaquetada en el repo.

## Casos de uso

- Investigacion sobre modelos con bucles recurrentes en una sola GPU: el modelo permite experimentar con distintos `num_loops` (1 a 4) y comparar perplejidad y latencia sin disponer de un cluster.
- Prototipado de asistentes conversacionales en ingles en portatiles con GPU de 8 GiB, aprovechando la cuantizacion W4A16 y el bajo consumo de memoria (pico de 4.321 GiB medido con NVML).
- Evaluacion de decodificacion especulativa con MTP-4: el sidecar esta disenado para reducir pasos completos y permite medir aceptacion de tokens predichos en distintos dominios (matematicas, WikiText-2, C4).
- Generacion de codigo asistida en local: la combinacion de 4 bits en la mayoria de lineales y BF16 en activaciones permite ejecutar el modelo en GPUs consumer para tareas de autocompletado y generacion de scripts.
- Analisis de eficiencia energetica en hardware de consumo: el repo incluye telemetria NVML de la RTX 3080 Laptop (1,632 J/tok, 0,6128 tok/J, 80,02 W de promedio).
- Banco de pruebas de cuantizacion mixta: permite reproducir el protocolo de sensibilidad de pesos y comparar la perplejidad frente al base BF16 en WikiText-2, C4 y Math.

## Benchmarks y rendimiento

Perplejidad en validacion con cuatro bucles:

| Evaluacion | Base BF16 | Prototipo W4A16 | Razon |
|---|---:|---:|---:|
| WikiText-2, 256 tokens | 10,5536 | 10,3515 | 0,9808x |
| C4, 256 tokens | 19,3163 | 19,0282 | 0,9851x |
| Math, 256 tokens | 2,2761 | 2,2070 | 0,9696x |
| WikiText-2, 1.024 tokens | 8,2255 | 8,2830 | 1,0070x |

Rendimiento medido en RTX 3080 Laptop GPU (8 GiB):

- Decodificacion: 57,58 tok/s de media en 252 tokens generados sobre cuatro prompts (matematicas, codigo, prosa y chat).
- Throughput agregado con prefill: 49,03 tok/s.
- Memoria: pico GPU-wide 4.425,2 MiB (4,321 GiB) segun NVML; pico de PyTorch 3.662,43 MiB.
- Sidecar MTP-4: decodificacion entre 41,61 y 47,08 tok/s; tres variantes coinciden con la referencia greedy en 192 tokens; la variante con suffix lookup difiere en 41 de 192 tokens.
- Aceptacion del sidecar: longitud media emitida por verificacion 3,546 en matematicas, 1,414 en WikiText-2 y 1,151 en C4; acuerdo de la primera cabeza 90,4 % en matematicas, 35,5 % en WikiText-2 y 13,9 % en C4.
- Consumo: 80,02 W de media, 1,632 J/tok (incluye prefill), 0,6128 tok/J, 2,60967 Wh en una ejecucion de 116,80 s, temperatura maxima muestreada 78 °C.

## Requisitos de hardware

- VRAM para inferencia: 4,32 GiB de pico medidos con NVML en la RTX 3080 Laptop; peso de modelo 2,84 GiB en safetensors.
- GPU probada: RTX 3080 Laptop (Ampere, 8 GiB).
- Cabe en GPU consumer de 8 GiB o superiores (familia RTX 30/40/50 con Ampere o superior; se requieren kernels CUDA fusionados de Ampere en el runtime del autor).
- Despliegue: el release incluye implementacion de Transformers (`trust_remote_code=True`); el runtime propio del autor usa CUDA con grafos de decodificacion capturados y kernels fusionados. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Entorno validado: PyTorch 2.15.0 y Transformers 5.24.0, con CUDA, safetensors, Accelerate y Triton.
- Latencia y throughput: 57,58 tok/s en decodificacion y 49,03 tok/s con prefill en la configuracion de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 2.0 4B CrystalSpec W4A16 Prototype | 1,88 B (esquema mixto) | no disponible | Perplejidad WikiText-2 256: 10,3515; 57,58 tok/s en RTX 3080 Laptop | OpenMDW 1.1 | Hugging Face, 0 descargas |
| NVIDIA Nemotron-Labs Dory2.0-4B-BF16 (base) | 4 B (BF16) | no disponible | Perplejidad WikiText-2 256: 10,5536 | OpenMDW 1.1 (upstream) | Hugging Face, pesos 8,23 GB |
| Otros modelos cuantizados de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La perplejidad no mide correccion: el propio autor advierte que valores mas bajos no implican respuestas correctas.
- El sidecar MTP-4 pierde calidad fuera del dominio de matematicas: el acuerdo de la primera cabeza cae del 90,4 % en matematicas al 13,9 % en C4, y la variante con suffix lookup se desvia en 41 de 192 tokens.
- El kernel fusionado de squared-ReLU sparse puede procesar contribuciones en orden distinto; el redondeo BF16 cerca de un margen nulo entre los dos logits mas altos puede cambiar el token greedy entre ejecuciones identicas.
- Las mediciones de energia son telemetria provisional y no controlada; el autor advierte que no son una reclamacion de eficiencia controlada.
- Requiere `trust_remote_code=True` y el autor recomienda revisar el codigo Python empaquetado antes de ejecutarlo.
- Licencia OpenMDW 1.1 (marcada como `other` en metadatos); comprobar sus terminos para uso comercial, ya que no se describe en la informacion disponible.
- Es un prototipo de investigacion sin descargas ni likes en el momento de la consulta; no hay validacion independiente.
- No se especifica la longitud de contexto soportada ni datos sobre sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Dory-2.0-4B-CrystalSpec-W4A16-Prototype
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper referenciado (arXiv): https://arxiv.org/abs/2610.12582
- Archivos del repo: `LICENSE`, `NOTICE_UPSTREAM_LICENSE.txt`, `NVML_TELEMETRY.json`, `SHA256SUMS` (en la misma URL de Hugging Face)
