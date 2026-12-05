# exalandru/MOSS-Image-SFT-Quantum-MLX

## Resumen

MOSS-Image-SFT-Quantum-MLX es una conversión no oficial del checkpoint SFT de MOSS-Image, un modelo de texto a imagen desarrollado por el equipo OpenMOSS (MOSI.AI), empaquetada en formato MLX para su ejecución en Apple Silicon. El repositorio, publicado por el usuario exalandru, contiene tres variantes cuantizadas (8, 6 y 4 bits) del transformador de difusión (DiT) y del codificador de texto, junto con un VAE y un tokenizador compartidos que se mantienen idénticos a los originales. No se trata de un lanzamiento oficial de OpenMOSS, sino de una redistribución derivada bajo licencia Apache-2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de difusión de texto a imagen de gran tamano en hardware de consumo de Apple, algo que el checkpoint original en PyTorch no facilita. Las cuantizaciones reducen el peso descargable desde los 35,6 GB del repositorio completo hasta 9,06 GB en la variante de 4 bits, manteniendo un VAE en fp32 sin modificar. El modelo base se describe en el informe técnico arXiv 2610.23374.

Es importante subrayar que estos pesos no son compatibles con PyTorch ni diffusers: están pensados para cargarse a través de Quantum Image Studio, la aplicación del mismo autor que gestiona el manifiesto `quantum-model.json` de cada variante. Para uso con el ecosistema estándar debe recurrirse al checkpoint original OpenMOSS-Team/MOSS-Image-SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto a imagen con DiT (transformador de difusión) y codificador de texto separado; VAE compartido |
| Parametros totales | no disponible (solo se publican tamanos en disco por componente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (MLX affine, group size 64) sobre pesos 2-D con dimensión de entrada divisible por 64; resto en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (reempaquetados en shards propios), manifiesto `quantum-model.json` por variante |

Tabla de variantes y tamanos en disco:

| Variante | DiT | Codificador de texto | Descarga total (con VAE y tokenizador) | Memoria unificada recomendada |
|---|---|---|---|---|
| q8 (8 bits) | 5,40 GB | 9,39 GB | 15,06 GB | 24 GB |
| q6 (6 bits) | 4,13 GB | 7,66 GB | 12,06 GB | 24 GB |
| q4 (4 bits) | 2,86 GB | 5,93 GB | 9,06 GB | 24 GB |

El VAE ocupa 0,25 GB en fp32 y es idéntico al original. El repositorio completo suma 35,63 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo de difusión para generación de imágenes condicionada por texto, compuesto por un DiT (transformador de difusión) y un codificador de texto independiente, más un VAE que decodifica las latentes en píxeles. El repositorio no documenta el número de parámetros ni la composición del dataset de entrenamiento; esa información corresponde al informe técnico de MOSS-Image (arXiv 2610.23374), no incluido en la model card de esta conversión. Tampoco se detalla si el checkpoint SFT incorpora etapas de RLHF, DPO u otro ajuste por preferencias.

La innovación técnica de esta ficha no está en el entrenamiento, sino en la conversión: se aplicó cuantización afín de MLX (peso empaquetado en `uint32` más escalas y sesgos en `bfloat16`) a cada peso 2-D cuya dimensión de entrada es divisible por 64, con group size 64. Se eliminaron del codificador de texto la torre visual (`visual.*`) y `lm_head`, innecesarios para generar imágenes, y del DiT el buffer `rope.bands`, que el motor recalcula. Los shards se reempaquetaron y los ficheros `config.json`, el VAE y el tokenizador se mantienen byte a byte idénticos al original (verificado por SHA-256). No hubo entrenamiento, ajuste fino ni mezcla de pesos.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (pipeline text-to-image), con resolución validada de 512×512 en la prueba de humo.
- Tres niveles de precisión que permiten intercambiar calidad por huella de memoria y velocidad en Apple Silicon.
- Ejecución nativa en MLX sobre memoria unificada de Apple, sin necesidad de GPU dedicada.
- Carga gestionada mediante manifiestos con verificación SHA-256 de cada fichero.
- Capacidades multilingües: no disponibles (la model card no documenta idiomas del codificador de texto).
- Tool calling, agentes, razonamiento multi-paso, visión de entrada o audio: no disponibles; es un modelo exclusivamente de texto a imagen.

## Casos de uso

- Prototipado de ilustraciones en un Mac: un desarrollador con un equipo Apple Silicon de 24 GB de memoria unificada puede cargar la variante q4 (9,06 GB de descarga) y generar imágenes 512×512 para maquetas o pruebas de concepto sin salir del entorno local.
- Generación de imágenes por lotes en local con privacidad: al ejecutarse íntegramente en el equipo, los prompts y las imágenes no se envían a servicios externos, lo que resulta adecuado para material sensible o confidencial.
- Evaluación comparativa de cuantizaciones: las tres variantes (q8, q6, q4) permiten medir empíricamente la pérdida de calidad frente a la reducción de memoria y tiempo de inferencia antes de fijar una precisión para producción.
- Integración en Quantum Image Studio: el caso de uso previsto por el autor es cargar los pesos desde el almacén compartido de la aplicación, que interpreta el `quantum-model.json` y resuelve las dependencias del VAE y el tokenizador.
- Demostraciones y docencia: el tamano contenido de la variante q4 facilita montar talleres o demos de difusión texto a imagen en portátiles Apple sin infraestructura de servidor.
- Canal de distribución para usuarios de MLX: sirve como espejo cuantizado del checkpoint oficial para quienes ya trabajan con el stack MLX y no quieren convertir los pesos por su cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que cada variante se cargó y ejecutó de extremo a extremo para generar una imagen de 512×512 como prueba de humo, sin evaluación de calidad publicada.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 24 GB para las tres variantes (q8, q6 y q4).
- Descarga en disco: 15,06 GB (q8), 12,06 GB (q6) y 9,06 GB (q4), incluyendo el VAE y el tokenizador compartidos; el repositorio completo ocupa 35,63 GB.
- Hardware objetivo: Apple Silicon con MLX; no se documentan GPU NVIDIA ni AMD.
- GPU de consumo: no aplica en el sentido habitual; el requisito es un Mac con memoria unificada suficiente, no una tarjeta gráfica dedicada.
- Despliegue: exclusivamente mediante Quantum Image Studio (Quantum Suite), que carga los ficheros a través de su almacén de modelos compartido. No es compatible con vLLM, llama.cpp, Ollama, TGI ni diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| MOSS-Image-SFT-Quantum-MLX (esta ficha) | Difusión texto a imagen, cuantizado MLX | no disponible | no disponible | Apache-2.0 | safetensors MLX, solo Quantum Image Studio |
| OpenMOSS-Team/MOSS-Image-SFT | Difusión texto a imagen, original | no disponible | no disponible | Apache-2.0 | safetensors PyTorch, diffusers |
| Otros modelos texto a imagen de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; la referencia más fiable es el checkpoint original del que deriva esta conversión, que comparte arquitectura y pesos pero no cuantización ni formato de carga.

## Limitaciones y advertencias

- No es un lanzamiento oficial de OpenMOSS ni de MOSI.AI; es una conversión de terceros y cualquier problema de calidad debe atribuirse a la cuantización, no al modelo original.
- No es compatible con PyTorch ni diffusers: no puede usarse como sustituto directo del checkpoint original en pipelines estándar.
- Solo se ha validado con una prueba de humo de una imagen 512×512; no hay evaluación de calidad publicada, por lo que se desconoce la degradación real de las variantes q6 y q4.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinación visual; deben asumirse los del modelo base, no descritos aquí.
- Se han eliminado componentes del codificador de texto (torre visual y `lm_head`) y del DiT (`rope.bands`); aunque el autor los considera innecesarios para generar imágenes, cualquier uso distinto del previsto puede fallar.
- Licencia Apache-2.0 heredada del original: permite uso comercial, pero exige conservar el aviso de atribución y la declaración de cambios recogida en `NOTICE`.
- Dependencia de una herramienta concreta (Quantum Image Studio) para cargar los pesos, lo que limita la portabilidad y la integración en pipelines propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado su funcionamiento más allá de la prueba del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/MOSS-Image-SFT-Quantum-MLX
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/tree/f972bd4b4b9e3852133cc5da954d87bc32cd8fb9
- Repositorio del modelo original: https://github.com/OpenMOSS/MOSS-Image
- Informe técnico (arXiv): https://arxiv.org/abs/2610.23374
- Conversor Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
