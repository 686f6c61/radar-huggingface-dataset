# Davidwang215/dmvae

## Resumen

DM-VAE es un conjunto de pesos de inferencia para un tokenizador VAE (variational autoencoder) y generadores LightningDiT-XL/1 entrenados sobre ImageNet a resolución 256x256. Lo publica el usuario Davidwang215 en Hugging Face, con el código de inferencia alojado en el repositorio GitHub ustcchx/DM-VAE. El modelo resuelve generación de imágenes incondicional (sin prompt de texto) mediante un esquema de difusión en el espacio latente: un VAE comprime la imagen a un latente y un transformer de difusión (LightningDiT) genera dicho latente, que el VAE decodifica de vuelta a píxeles.

La relevancia de esta publicación es acotada: se trata de pesos de inferencia presentados como material complementario de una investigación sobre tokenizadores VAE para difusión latente, no de un modelo de propósito general. El repositorio ocupa 8,7 GB e incluye dos variantes de tokenizador (f16d32 y f16d64, donde 16 es el factor de downsampling y 32/64 el número de canales latentes) junto con sus generadores LightningDiT asociados en distintos puntos de entrenamiento (50, 64 y 400 épocas).

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a un modelo de imagen) ni los idiomas soportados. La licencia declarada es Apache 2.0 y los pesos se distribuyen en formato safetensors con precisión original preservada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VAE (tokenizador latente) + LightningDiT-XL/1 (transformer de difusión) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generación de imágenes) |
| Tipos de cuantización | no disponible; los pesos conservan su precisión original (safetensors, soporte bf16 en inferencia) |
| Idiomas soportados | no disponible (generación de imágenes, sin condicionamiento textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resolución de entrenamiento | ImageNet-256 (256x256) |
| Variantes | f16d32 (VAE 50ep; DiT 64ep y 400ep) y f16d64 (VAE 50ep; DiT 400ep) |
| Tamaño del repositorio | 8,7 GB |
| Librería | PyTorch |
| Pipeline | unconditional-image-generation |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas acopladas. Por un lado, un VAE que actúa como tokenizador: comprime imágenes de 256x256 a un latente con factor de downsampling 16 y 32 o 64 canales según la variante (f16d32 o f16d64). Por otro, un generador LightningDiT-XL/1, un transformer de difusión que opera sobre ese espacio latente y produce las muestras. Cada generador debe usarse con el tokenizador y la normalización de canales correspondientes, definidos en los ficheros `configs/d32.json` y `configs/d64.json`.

El entrenamiento se realizó sobre ImageNet a 256x256. Los pesos publicados corresponden a distintos checkpoints: los VAE a 50 épocas y los LightningDiT a 64 y 400 épocas (la variante f16d32 ofrece ambos; la f16d64 solo el de 400 épocas). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet, ni si hubo fases de RLHF o DPO (poco habituales en generación de imágenes incondicional). La innovación técnica destacable es el uso de un tokenizador VAE con mayor número de canales latentes (32 o 64) frente a los 4 o 16 habituales en otros VAEs de difusión, lo que busca preservar más información en el latente. El código de inferencia soporta muestreo IG_TS y CFG por intervalos opcional mediante el flag `--cfg`.

## Capacidades

- Generación de imágenes incondicional a 256x256 sobre el dominio de ImageNet (1000 clases).
- Muestreo en espacio latente mediante difusión con el generador LightningDiT-XL/1.
- Selección de clase objetivo (por ejemplo, `--classes 207` en los ejemplos de la model card) para condicionar la generación a una categoría de ImageNet.
- Muestreo IG_TS y classifier-free guidance por intervalos opcional (`--cfg`).
- Verificación de integridad de pesos mediante SHA-256 en el cargador.
- Carga estricta de arquitectura según los JSON de configuración.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente generativo de imágenes.

## Casos de uso

- Investigación en tokenizadores latentes: comparar el efecto del número de canales latentes (32 frente a 64) sobre la calidad de reconstrucción y generación, usando las dos variantes publicadas con el mismo VAE base a 50 épocas.
- Reproducción de experimentos de difusión latente: el repositorio incluye checkpoints en distintos puntos (64 y 400 épocas) que permiten estudiar la evolución del entrenamiento y la convergencia del generador.
- Generación de imágenes sintéticas de ImageNet para aumento de datos: muestrear clases concretas para ampliar datasets de entrenamiento en tareas de clasificación o detección.
- Evaluación de métricas generativas (FID, IS) sobre ImageNet-256: servir como baseline reproducible con pesos verificados por SHA-256.
- Docencia y demostraciones de difusión latente: el script `inference.py` con flags de variante, épocas, clase, dispositivo y precisión facilita ejemplos prácticos en cursos de modelos generativos.
- Estudio de la decodificación VAE: analizar cómo el tokenizador reconstruye imágenes a partir de latentes generados, comparando las variantes d32 y d64 en términos de fidelidad y coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio pesa 8,7 GB e incluye varios checkpoints; en inferencia solo se cargan un VAE y un LightningDiT simultáneamente. Con precisión bf16 (soportada por `inference.py` mediante `--precision bf16`) el consumo es inferior al de fp32, pero no se especifica una cifra concreta.
- GPU recomendadas: no disponible en la información proporcionada. El script admite `--device cuda`, por lo que requiere una GPU con CUDA.
- ¿Cabe en GPU de consumo? No confirmado. Dado el tamaño del repositorio y la ausencia de datos de parámetros, no se puede asegurar; se recomienda probar en GPUs con suficiente VRAM y precisión bf16.
- Opciones de despliegue: el código oficial es el repositorio GitHub ustcchx/DM-VAE, instalable con `pip install -e ".[hub]"` y `safetensors`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Canales latentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DM-VAE (este) | VAE + LightningDiT-XL/1 | 256x256 | 32 o 64 | Apache 2.0 | Hugging Face + GitHub |
| SD-VAE (Stable Diffusion) | VAE | 512x512 (típico) | 4 | CreativeML OpenRAIL-M | Ampliamente disponible |
| DiT-XL/2 (paper) | Transformer de difusión | 256x256 | 4 (con SD-VAE) | Código MIT / pesos variables | GitHub oficial |

No se dispone de datos de rendimiento comparativo (FID, IS) en la información proporcionada para establecer una comparación cuantitativa con estos u otros modelos. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo de generación incondicional: no acepta prompts de texto; el control se limita a la clase de ImageNet seleccionada.
- Dominio restringido a ImageNet-256: no está pensado para imágenes arbitrarias, alta resolución ni dominios fuera de las 1000 clases de ImageNet.
- Sin datos de benchmarks publicados: no se puede evaluar su calidad generativa de forma objetiva a partir de la información disponible.
- Sesgos: al entrenarse sobre ImageNet, hereda los sesgos de representación de dicho dataset (clases desequilibradas, estereotipos visuales), aunque no se detallan en la model card.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes plausibles pero incorrectas respecto a la clase solicitada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del código de inferencia en el repositorio GitHub y de los datos de entrenamiento subyacentes.
- Repositorio con pocas descargas (19) y un solo like: proyecto de investigación con escasa validación comunitaria; los pesos y el código deben tratarse con cautela en producción.
- Fechas de creación y actualización en 2026: verificar la vigencia y el mantenimiento del repositorio antes de integrarlo.
- No se especifican requisitos de hardware ni latencias: es necesario hacer pruebas propias antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davidwang215/dmvae
- Código de inferencia (GitHub): https://github.com/ustcchx/DM-VAE
- Configuraciones de arquitectura: `configs/d32.json` y `configs/d64.json` dentro del repositorio de pesos
- Pesos VAE: `vae/dmvae-f16d32-50ep.safetensors`, `vae/dmvae-f16d64-50ep.safetensors`
- Pesos LightningDiT: `lightningdit/lightningdit-f16d32-64ep.safetensors`, `lightningdit/lightningdit-f16d32-400ep.safetensors`, `lightningdit/lightningdit-f16d64-400ep.safetensors`
