# Codixor/seethrough-burn

## Resumen

Codixor/seethrough-burn es una conversion de los checkpoints upstream de See-Through (proyecto shitagaki-lab/see-through) a Burnpack v1 (`.bpk`), el formato de pesos autodescriptivo y verificado por SHA-256 del framework de inferencia en Rust Burn 0.22.1. El repositorio empaqueta cinco checkpoints en BF16 que cubren el pipeline completo de descomposicion de capas y estimacion de profundidad basado en difusion: el UNet de LayerDiff 3D, el UNet de profundidad Marigold 3D, el decodificador VAE RGBA transparente, los AutoencoderKL de SDXL y Marigold y las tablas de prompts CLIP precalculadas.

El modelo resuelve un problema concreto: la generacion y descomposicion de imagenes con transparencia (canal alfa) y estructura en capas a partir de una imagen de entrada, con estimacion de profundidad densa como etapa del pipeline. Es relevante para desarrolladores que necesitan ejecutar este tipo de modelos de difusion en entornos Rust puros, sin dependencias de Python/PyTorch en produccion, y con integridad de pesos verificable criptograficamente.

El repositorio ocupa 11,1 GB en total y no tiene descargas ni likes en el momento de la consulta. No se publican datos de parametros agregados, longitud de contexto ni idiomas; el pipeline declarado en Hugging Face es `depth-estimation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (LayerDiff 3D y Marigold 3D) + VAE (Transparent VAE, AutoencoderKL de SDXL y Marigold) + tablas CLIP precalculadas |
| Parametros totales | No disponible (el repo agrupa 2.452 tensores en layerdiff3d y 990 en marigold3d; no se declara el total agregado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (los VAE de SDXL y Marigold se convierten a F32 en tiempo de ejecucion) |
| Idiomas soportados | No disponible |
| Licencia | openrail++ (CreativeML Open RAIL++-M, heredada de los pesos upstream) |
| Formato de pesos | Burnpack v1 (`.bpk`), con verificacion SHA-256 y fichero `SHA256SUMS.txt` |

Detalle de los checkpoints incluidos en `bf16/`:

| Fichero | Tamano exacto | Tamano | Descripcion | SHA-256 |
|---|---:|---:|---|---|
| `layerdiff3d_bf16.bpk` | 8.142.868.744 B | 7,58 GiB | UNet LayerDiff 3D (2.452 tensores, BF16) | `17c8afa1d34bcb0737fc1d92cb1917bc8356fc16146542a71dc06d82e0057a96` |
| `marigold3d_bf16.bpk` | 2.426.477.320 B | 2,26 GiB | UNet de profundidad Marigold 3D (990 tensores, BF16) | `82aa6dd575ff37f4fef9aae047196472b7b5f4462357cb00409ed3191cb755b0` |
| `trans_vae_bf16.bpk` | 208.282.888 B | 198,63 MiB | Decodificador VAE RGBA transparente (BF16) | `484f1fb77f86ff107ed6acd16e17ca33e094932e07e7ed3bef5050b88943e796` |
| `sdxl_vae_bf16.bpk` | 167.335.944 B | 159,58 MiB | AutoencoderKL de SDXL (BF16; upcast a F32 en runtime) | `f545b2223edad6ef866489f5572a1042859af5190d9570f05a0972d4c55300a5` |
| `marigold_vae_bf16.bpk` | 167.335.944 B | 159,58 MiB | AutoencoderKL de Marigold (BF16; upcast a F32 en runtime) | `4f628fb32bbf33243071d659cc2c432202192fdee57ba2d6e01544cc3b728aa5` |
| `prompts_bf16.bpk` | 7.635.712 B | 7,28 MiB | Tablas CLIP precalculadas de 24 etiquetas de LayerDiff v3 y prompt vacio de Marigold | `bd3f0a658429131eecf81dc69bb66fd4500201ed69c7d04ee5c3a514b8e56079` |

## Arquitectura y entrenamiento

La arquitectura es la del pipeline See-Through upstream: un UNet de difusion LayerDiff 3D (2.452 tensores, BF16) que genera/descompone capas con canal alfa, un UNet de profundidad Marigold 3D (990 tensores, BF16) para estimacion de profundidad consistente con la generacion, y una bateria de decodificadores VAE (Transparent VAE para salida RGBA, AutoencoderKL de SDXL y AutoencoderKL de Marigold). Las tablas de prompts CLIP se precalculan y se empaquetan en `prompts_bf16.bpk` (24 etiquetas de LayerDiff v3 y el prompt vacio de Marigold), evitando cargar el text encoder en tiempo de inferencia.

Este repositorio no entrena nada: es una conversion de formato de los pesos upstream `layerdifforg/seethroughv0.0.2_layerdiff3d` y `24yearsold/seethroughv0.0.1_marigold` a Burnpack v1, un formato autodescriptivo con verificacion SHA-256 pensado para Burn 0.22.1 (Rust). Los VAE de SDXL y Marigold se almacenan en BF16 pero se convierten a F32 en tiempo de ejecucion. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni si hubo RLHF o DPO en el entrenamiento upstream.

## Capacidades

- Descomposicion de imagenes en capas con transparencia (RGBA) mediante el UNet LayerDiff 3D.
- Estimacion de profundidad densa 3D mediante el UNet Marigold 3D, co-disenado para alinearse con la generacion de capas.
- Generacion de imagenes con canal alfa usando el decodificador VAE transparente.
- Inferencia en Rust puro sobre Burn 0.22.1, sin runtime de Python.
- Integridad de pesos verificable: cada checkpoint incluye SHA-256 y un `SHA256SUMS.txt` ejecutable con `sha256sum -c`.
- Uso de prompts precalculados de CLIP (24 etiquetas), lo que reduce el coste de inferencia al no requerir el text encoder.
- No consta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues declaradas.

## Casos de uso

- Descomposicion de capas para edicion grafica: dado un render o una imagen, generar capas RGBA separadas (personaje, fondo, elementos) que se puedan editar individualmente en GIMP, Krita o Photoshop. La salida viene de LayerDiff 3D y el VAE transparente.
- Generacion de sprites y assets con transparencia: crear sprites de videojuego con canal alfa directamente, sin matting manual posterior, usando el decodificador VAE RGBA.
- Canal de profundidad para 2.5D y parallax: generar mapas de profundidad con Marigold 3D para parallax en web, motion graphics o arte 2.5D, sin depender de librerias de profundidad en Python.
- Pipelines de inferencia embebidos en servicios Rust: si el backend ya esta escrito en Rust, este repo evita introducir un entorno PyTorch en produccion y permite verificar los pesos al desplegar.
- Aplicaciones de escritorio con requisitos de seguridad: modelos de vision-generacion con verificación SHA-256 de pesos y sin dependencias dinamicas de Python, adecuados para distribucion cerrada.
- Investigacion en difusion con LayerDiff 3D: reutilizar los pesos Burnpack como base para experimentos de composicion en capas dentro del ecosistema Burn, con los mismos valores numericos que los originales BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los checkpoints suman unos 11,1 GB en disco; en memoria BF16 se necesitan aproximadamente 10,6 GB solo de pesos (7,58 GiB + 2,26 GiB + 198,63 MiB + dos VAE de 159,58 MiB + 7,28 MiB).
- Los VAE de SDXL y Marigold se convierten a F32 en tiempo de ejecucion, lo que anade una huella adicional de unos 0,3 GB por cada uno.
- Como referencia, una GPU consumer de 24 GB (RTX 3090, RTX 4090) es el minimo realista para ejecutar el pipeline completo en BF16 con margen para activaciones.
- En GPUs de datacenter (A100 40/80 GB, H100 80 GB) el pipeline cabe con holgura y permite mayor tamano de lote.
- El marco de despliegue es Burn 0.22.1 en Rust; los formatos habituales de Python (vLLM, TGI, llama.cpp, Ollama) no aplican a este repositorio por estan orientados a transformers LLM y a GGUF/safetensors.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Codixor/seethrough-burn | No disponible (repo de 11,1 GB, 6 checkpoints) | No disponible | depth-estimation (LayerDiff 3D + Marigold 3D) | openrail++ | Hugging Face, formato `.bpk` |
| layerdifforg/seethroughv0.0.2_layerdiff3d | No disponible | No disponible | Generacion de capas | openrail++ | Hugging Face, pesos upstream |
| 24yearsold/seethroughv0.0.1_marigold | No disponible | No disponible | Estimacion de profundidad | openrail++ | Hugging Face, pesos upstream |
| shitagaki-lab/see-through | No disponible | No disponible | Pipeline completo (codigo de investigacion) | No disponible en la informacion | GitHub |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a estos u otros modelos.

## Limitaciones y advertencias

- No se publican datos de idiomas soportados; el modelo es de vision (imagen a capas y profundidad) y no consta una evaluacion de capacidades multilingues.
- No se han publicado benchmarks ni evaluaciones de calidad, por lo que el rendimiento frente a otros metodos de descomposicion en capas y profundidad no se puede dimensionar.
- La licencia CreativeML Open RAIL++-M presenta restricciones de uso aceptable heredadas de los pesos upstream y exige revisar sus terminos antes de uso comercial.
- El repositorio no contiene el pipeline de inferencia completo ni codigo de ejemplo en la informacion disponible; se asume que el consumidor debe construir el forward de inferencia con Burn a partir de los checkpoints individuales.
- No es un modelo de texto: no debe esperarse generacion de texto, tool calling ni agentes.
- El coste de memoria y almacenamiento (11,1 GB) y la conversion a F32 de los VAE pueden ser un cuello de botella en hardware de gama baja.
- Al ser una conversion de formato, cualquier sesgo o alucinacion visual del modelo upstream se hereda sin cambios.
- El repo tiene 0 descargas y 0 likes; no hay evidencia communitaria de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Codixor/seethrough-burn
- Modelo upstream LayerDiff 3D: https://huggingface.co/layerdifforg/seethroughv0.0.2_layerdiff3d
- Modelo upstream Marigold: https://huggingface.co/24yearsold/seethroughv0.0.1_marigold
- Codigo de investigacion See-Through: https://github.com/shitagaki-lab/see-through
- Framework Burn: https://github.com/tracel-ai/burn
