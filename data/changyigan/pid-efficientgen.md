# ChangyiGan/PiD-EfficientGen

## Resumen

PiD-EfficientGen es un conjunto de decodificadores de difusión de píxeles (pixel diffusion decoders) publicados por el usuario ChangyiGan sobre el modelo base nvidia/PiD. Su función es convertir un latente de baja resolución en una imagen RGB con el cuádruple de anchura y altura, es decir, actúa como etapa de superresolución dentro de un pipeline de generación texto-a-imagen. El paquete incluye dos decodificadores (VDN y DMD2) y tres configuraciones de ejemplo que alimentan el latente con Z-Image-Turbo.

La innovación principal es la variante "PiD Hybrid": sustituye la atención de los 14 bloques PixelDiT por atención de ventana deslizante combinada con memoria delta por cuadrantes (QDM), manteniendo intactos los bloques de píxeles nativos PiT. Sobre esa base se destila un estudiante DMD2 que reduce la inferencia de 25 pasos con CFG 5 a solo 4 pasos con CFG 1, lo que rebaja de forma drástica el coste computacional de la decodificación a 4K.

El modelo es relevante ahora porque aborda uno de los cuellos de botella más caros de los pipelines de difusión actuales: la decodificación de latentes a resoluciones de 4K. Al combinar atención local con memoria recurrente y destilación de pocos pasos, permite generar imágenes de alta resolución en una sola GPU BF16-capaz, aunque su licencia NSCLv1 restringe el uso a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de difusión de píxeles híbrido: 14 bloques PixelDiT con atención de ventana deslizante y memoria delta por cuadrantes (QDM), más bloques de píxeles nativos PiT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada latente de baja resolución) |
| Tipos de cuantizacion | no disponible; los ejemplos se ejecutan en BF16 |
| Idiomas soportados | no disponible (modelo de imagen; el texto lo aporta Z-Image-Turbo y Gemma-2-2b-it) |
| Licencia | NSCLv1 (NVIDIA Source Code License v1), solo investigación y evaluación no comercial |
| Formato de pesos | model.pt (PyTorch) junto con config.json por paquete |

## Arquitectura y entrenamiento

El decodificador parte de la arquitectura PiD de NVIDIA y la modifica en la variante Hybrid: los 14 bloques PixelDiT abandonan la atención completa y pasan a atención de ventana deslizante con QDM, que escribe memoria delta por cuadrantes con un stride configurable. Los bloques PiT de píxeles se conservan sin cambios. El adaptador VDN continúa el checkpoint Halo2 etapa B con atención deslizante y requiere el checkpoint oficial PiD v1.5 FLUX undistilled (`model_ema_bf16.pth`).

El estudiante DMD2 completo se inicializó desde el paso 7.629 del VDN y se destiló con el profesor PiD undistilled, usando cuatro actualizaciones con pesos `[0.999, 0.866, 0.634, 0.342, 0.0]`. La configuración sparse reutiliza los mismos pesos del estudiante pero escribe una columna de parches de cada dos, manteniendo la convolución K/V. El pipeline completo encadena Z-Image-Turbo (generación del latente), Gemma-2-2b-it (codificación de texto) y el decodificador PiD. No se detalla en la información disponible el número de tokens ni la composición del dataset de entrenamiento.

## Capacidades

- Decodificación latente a RGB con factor de escala 4x en anchura y altura (hasta 4K).
- Superresolución imagen-a-imagen dentro de pipelines de difusión.
- Generación texto-a-imagen completa cuando se combina con Z-Image-Turbo y Gemma-2-2b-it.
- Tres modos de muestreo: Flow DPMS multistep (25 pasos, CFG 5), DMD2 SDE (4 pasos, CFG 1) y DMD2 SDE sparse (4 pasos, CFG 1, stride QDM 2).
- Salida reproducible con semilla configurable, más `metadata.json` y `generation.log` por ejecución.
- Soporte de resolución reducida (1024x1024) para comprobaciones rápidas.
- No se documentan tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Superresolución 4x en producción de imagen: el decodificador toma el latente de un modelo de difusión y lo eleva a 4K, integrándose como etapa final de un pipeline existente sin reentrenar el generador.
- Generación texto-a-imagen rápida con DMD2: con 4 pasos y CFG 1, la configuración destilada permite iterar prompts y semillas con un coste de inferencia muy inferior al de 25 pasos, adecuado para prototipado de conceptos.
- Restauración y ampliación de material visual: al ser un modelo image-to-image, puede emplearse para escalar imágenes de baja resolución manteniendo coherencia estructural gracias a los bloques PiT.
- Investigación en decodificadores de difusión: la comparación entre VDN, DMD2 y DMD2 sparse permite estudiar el compromiso entre calidad, pasos de muestreo y coste de memoria QDM en un mismo backbone.
- Evaluación de atención local frente a atención completa: la variante Hybrid sirve como banco de pruebas para medir el impacto de la ventana deslizante y la memoria delta en tareas de superresolución.
- Previsualización de assets en estudios de diseño: la salida a 1024x1024 con configuración reducida permite revisiones rápidas antes de lanzar la decodificación completa a 4K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA con soporte BF16; los ejemplos requieren memoria suficiente para decodificar a 4K (no se especifica la VRAM exacta).
- Entorno Conda con el runtime PiD-EfficientGen (`environment.yml`, instalación editable con pip).
- Almacenamiento para assets externos: paquetes del decodificador (repo de 3,3 GB), Gemma-2-2b-it, Z-Image-Turbo y, en el caso VDN, el checkpoint PiD v1.5 FLUX undistilled.
- Autenticación en Hugging Face (`hf auth login`) y aceptación de los términos de Gemma antes de descargar assets.
- Opciones de despliegue documentadas: scripts `infer.sh` del repositorio oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un decodificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiD-EfficientGen (DMD2) | Decodificador de difusión híbrido | 4x (hasta 4K) | 4 (CFG 1) | NSCLv1, no comercial | Hugging Face + GitHub |
| PiD-EfficientGen (VDN) | Decodificador de difusión híbrido | 4x (hasta 4K) | 25 (CFG 5) | NSCLv1, no comercial | Hugging Face + GitHub |
| nvidia/PiD | Decodificador de difusión de píxeles | 4x | no disponible | NSCLv1 | Hugging Face |
| yilwang/PiD-QDM-Halo2-4K | Decodificador con QDM | 4x | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Licencia NSCLv1: uso permitido únicamente para investigación o evaluación no comercial; el uso comercial está restringido.
- Los pesos son obras derivadas de NVIDIA PiD y PiD-QDM Halo2, con obligaciones de atribución y avisos que acompañan a ambos paquetes.
- Dependencia de assets externos (Gemma-2-2b-it, Z-Image-Turbo, checkpoint PiD v1.5): su ausencia provoca un error explícito y cada uno tiene sus propios términos de uso.
- Las rutas de los configs se resuelven desde el directorio de trabajo actual, lo que puede causar fallos si se ejecuta desde otra ubicación.
- Los directorios de resultados existentes están protegidos; es necesario definir un `paths.experiments` nuevo antes de repetir un ejemplo.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas; al ser un modelo de imagen, el sesgo depende en gran medida del generador de latentes y del codificador de texto.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- No se especifican requisitos exactos de VRAM para 4K, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangyiGan/PiD-EfficientGen
- Repositorio runtime (commit fijado): https://github.com/gcy-hub/PiD-EfficientGen/tree/61fe9001e21e9c1995a1a814db83f32ca42f2c19
- Modelo base NVIDIA PiD: https://huggingface.co/nvidia/PiD
- Modelo base PiD-QDM Halo2 4K: https://huggingface.co/yilwang/PiD-QDM-Halo2-4K
- Licencia NSCLv1: https://huggingface.co/ChangyiGan/PiD-EfficientGen/blob/main/LICENSE
- Avisos y revisiones upstream: https://huggingface.co/ChangyiGan/PiD-EfficientGen/blob/main/NOTICE.md
