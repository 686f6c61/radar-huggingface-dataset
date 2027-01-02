# HugMinjun/MotionJEPA3-DiT-checkpoints

## Resumen

MotionJEPA3-DiT-checkpoints es un repositorio de puntos de control (checkpoints) de un proceso de ajuste fino (fine-tuning) sobre el modelo NVIDIA Cosmos-Predict2.5-2B. Lo publica el usuario HugMinjun en Hugging Face y contiene los pesos guardados de una ejecución de entrenamiento completa, con estado del optimizador AdamW, número de paso y argumentos originales de entrenamiento. Cada checkpoint en formato PyTorch ocupa aproximadamente 24,8 GB y el repositorio completo alcanza los 990,4 GB.

El modelo subyacente, Cosmos-Predict2.5-2B de NVIDIA, es un modelo de difusión (DiT, Diffusion Transformer) orientado a generación y predicción de vídeo de mundo (world model). El ajuste fino añade, a partir del paso 25.500, cabezas auxiliares de máscara y flujo óptico, y desde el paso 45.000 incorpora un esquema de entrenamiento con dos ramas: un 70 % de datos condicionados por historial (rama A) y un 30 % de datos de imagen única controlada externamente (rama B), donde los controles aportan posiciones 3D futuras y movimiento.

Su relevancia reside en que documenta de forma exhaustiva la evolución del entrenamiento paso a paso (desde el paso 22.500 hasta el 56.000), lo que permite reproducir, reanudar o auditar el proceso de ajuste fino de un modelo de generación de vídeo de gran escala con controles de movimiento. No es un modelo listo para inferencia directa sin configurar el entorno de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) basado en NVIDIA Cosmos-Predict2.5-2B, con cabezas auxiliares de máscara y flujo óptico añadidas a partir del paso 25.500 |
| Parametros totales | 2B (según el modelo base Cosmos-Predict2.5-2B; el número exacto de parámetros del ajuste no está detallado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en precisión completa en PyTorch, no en formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | PyTorch (.pt), con estado AdamW, paso de entrenamiento y argumentos incluidos |

## Arquitectura y entrenamiento

El modelo parte de Cosmos-Predict2.5-2B, un Diffusion Transformer de NVIDIA diseñado para síntesis y predicción de vídeo. El ajuste fino reportado en este repositorio sigue una secuencia bien documentada. Hasta el paso 25.500, el modelo no dispone de cabezas auxiliares de máscara ni de flujo; los checkpoints de esa fase tienen 765 entradas de modelo y dos grupos de optimizador. A partir del paso 26.500 se incorporan 779 entradas y un tercer grupo de optimizador para las cabezas, introducidas tras el paso 25.500. El checkpoint del paso 26.500 es previo a la expansión a etiquetas completas de flujo óptico.

Desde el paso 45.000 el entrenamiento cambia a un esquema controlado: un 70 % de los datos corresponde a la rama A condicionada por historial y un 30 % a la rama B de imagen única con control externo, donde los controles aportan posiciones 3D futuras y movimiento. El paso 43.500 es el último checkpoint antes de esa transición. El tamaño de lote global es de 16 y el objetivo de entrenamiento original depende del checkpoint; la continuación desde el paso 49.500 fija un objetivo de 56.000 pasos. No se detallan el número total de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación y predicción de vídeo mediante difusión con Diffusion Transformer (DiT), heredadas del modelo base Cosmos-Predict2.5-2B.
- Condicionamiento por historial de vídeo (rama A) y generación controlada a partir de imagen única con controles externos de posición 3D y movimiento (rama B).
- Predicción de flujo óptico y máscaras auxiliares a partir de los checkpoints posteriores al paso 26.500.
- Reanudación y reproducción del entrenamiento: cada checkpoint incluye estado del optimizador AdamW, paso y argumentos originales.
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento de lenguaje natural: es un modelo de difusión de vídeo.

## Casos de uso

- Reproducción y auditoría de entrenamiento: investigadores que necesiten reanudar o comparar el ajuste fino pueden partir de cualquiera de los checkpoints listados (del paso 22.500 al 56.000) sustituyendo las rutas originales por rutas locales y usando la configuración y el paso real almacenado.
- Investigación en world models: el modelo sirve para estudiar la predicción de movimiento futuro condicionada por historial de vídeo (rama A) y comparar su comportamiento frente a la rama controlada externamente (rama B).
- Generación de vídeo controlada por movimiento: la rama B permite generar vídeo a partir de una imagen única guiada por posiciones 3D y vectores de movimiento externos, útil en prototipos de animación controlada.
- Estudio de flujo óptico: los checkpoints con cabezas de flujo óptico permiten extraer predicciones de flujo para investigación en estimación de movimiento y correspondencia temporal.
- Benchmarking de ajuste fino de modelos de difusión: la progresión de pasos documentada (con cambios de arquitectura en 25.500, 26.500, 43.500 y 45.000) facilita analizar cómo evoluciona el rendimiento con el entrenamiento.
- Recuperación ante fallos: el script `get_52k.py` y el manifiesto SHA-256 permiten descargar y verificar checkpoints concretos para reanudar un entrenamiento interrumpido en el paso deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los checkpoints completos de entrenamiento ocupan unos 24,8 GB cada uno en PyTorch, pero el modelo base es de 2B parámetros, por lo que la inferencia en precisión reducida requiere bastante menos memoria que el checkpoint de entrenamiento.
- GPU recomendadas: no disponible. El entrenamiento con lote global 16 y checkpoints de ~24,8 GB sugiere GPU de clase profesional (A100/H100), pero no se confirma.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio está orientado a entrenamiento y reanudación (PyTorch, script `get_52k.py` con `huggingface_hub`); no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio completo requiere 990,4 GB, lo que exige un espacio de disco considerable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MotionJEPA3-DiT-checkpoints (ajuste sobre Cosmos-Predict2.5-2B) | 2B (base) | no disponible | NVIDIA Open Model License | Hugging Face (checkpoints de entrenamiento) |
| NVIDIA Cosmos-Predict2.5-2B (modelo base) | 2B | no disponible | NVIDIA Open Model License | Hugging Face |
| Cosmos-Predict2.5 (otras variantes de NVIDIA) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| Otros modelos de difusión de vídeo comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene checkpoints de entrenamiento, no un modelo listo para usar en inferencia: cada archivo incluye estado del optimizador y argumentos originales, y las rutas originales deben sustituirse por rutas locales antes de reanudar.
- Los checkpoints pueden ser incompatibles entre sí por cambios de arquitectura: hasta el paso 25.500 no hay cabezas auxiliares; entre 26.500 y 43.500 hay tres grupos de optimizador; desde el paso 45.000 cambia el esquema de entrenamiento. Usar la configuración incorrecta puede impedir la reanudación.
- Los datos de entrenamiento y los clips de validación se almacenan por separado y no están en el repositorio, por lo que no se puede reproducir el entrenamiento completo sin esos datos.
- Licencia NVIDIA Open Model License: conviene revisar sus términos antes de cualquier uso comercial o de redistribución.
- Sesgos conocidos y riesgo de alucinación: no disponible.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad en la información disponible.
- El número de descargas es 0 y el repositorio es reciente (creado en diciembre de 2026), sin comunidad de uso demostrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HugMinjun/MotionJEPA3-DiT-checkpoints
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Guía de descarga y verificación: https://huggingface.co/HugMinjun/MotionJEPA3-DiT-checkpoints/blob/main/get_52k.py
- Manifiesto SHA-256: https://huggingface.co/HugMinjun/MotionJEPA3-DiT-checkpoints/blob/main/checkpoints/SHA256SUMS
