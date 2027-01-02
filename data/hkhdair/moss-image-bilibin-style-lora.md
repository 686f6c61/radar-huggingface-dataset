# hkhdair/MOSS-Image-Bilibin-Style-LoRA

## Resumen

MOSS-Image Bilibin Style LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes MOSS-Image Base, publicado por el usuario hkhdair. Su proposito es reproducir el lenguaje visual del ilustrador ruso Ivan Bilibin (1899-1912): contornos de tinta uniformes, rellenos planos de acuarela, patrones folcloricos y bordes decorativos. El adaptador se activa mediante la frase "Bilibin style illustration" al inicio del prompt.

El repositorio contiene un unico archivo de pesos en formato safetensors de aproximadamente 0,1 GB, coherente con un LoRA de rango 32 sobre un modelo base de difusion. Se distribuye bajo licencia Apache-2.0, heredada del modelo base OpenMOSS-Team/MOSS-Image-Base, y las 62 ilustraciones empleadas en el entrenamiento son de dominio publico.

Su relevancia actual es metodologica: el adaptador acompana a un articulo (Khdair y Rajabitanha, 2026) sobre desacoplamiento de estilo en arquitecturas DiT modernas, y publica una evaluacion cuantitativa de similitud de estilo y de riesgo de copia que permite valorar el grado real de transferencia estilistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image Base, modelo de difusion tipo DiT |
| Parametros totales | No disponible (rango 32; tamano del archivo 0,1 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (interfaz de prompts en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`moss_image_bilibin_style_v2_step1000.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con ai-toolkit sobre OpenMOSS-Team/MOSS-Image-Base, un modelo de difusion con arquitectura DiT (Diffusion Transformer) segun el articulo asociado. El entrenamiento se realizo durante 1000 pasos con una tasa de aprendizaje de 4e-4 en una unica NVIDIA L40S.

El conjunto de datos esta formado por 62 ilustraciones de dominio publico de Ivan Bilibin procedidas de Wikimedia Commons, con captions que describen solo el contenido y comienzan por la frase disparadora "Bilibin style illustration". El prompt de instancia documentado es exactamente esa misma frase. La configuracion de inferencia recomendada es MOSS-Image Base, entre 30 y 50 pasos, CFG 3 y fuerza de LoRA 1.0 (0.6-0.8 para un efecto mas suave).

## Capacidades

- Generacion de imagenes de texto a imagen con estilizacion consistente en la estetica de Bilibin.
- Control de borde decorativo mediante instrucciones explicitas: "The scene is framed by a decorative border." o "The scene has no border and fills the whole picture."
- Reduccion de marcas tipo firma mediante prompt negativo: `signature, monogram, initials, handwriting, lettering, text, watermark`.
- Ajuste de intensidad del estilo variando la fuerza del LoRA entre 0.6 y 1.0.
- Preservacion del sujeto del prompt: segun la evaluacion del autor, los sujetos se mantienen en gran medida.
- No dispone de capacidades de vision, audio, tool calling ni agentes; es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion editorial de cuentos y libros infantiles: el LoRA genera escenas con contornos de tinta y rellenos planos de acuarela, adecuados para maquetacion de cuentos de hadas o relatos folcloricos, con control opcional de marco decorativo.
- Diseno de portadas y carteles de eventos culturales de tematica eslava o folk: la frase disparadora fija el estilo y el prompt describe el motivo, con fuerza de LoRA reducida (0.6-0.8) para integrar el estilo con tipografia y layout propios.
- Creacion de material para juegos de rol o ambientacion fantastica: generacion rapida de ilustraciones de escenarios (torres, bosques, fortalezas) en un estilo coherente para libros de campana o fichas de personaje.
- Prototipado de direccion de arte: la evaluacion cuantitativa del autor permite comparar rapidamente variantes con y sin LoRA antes de decidir una linea visual, usando los mismos 40 prompts de prueba como referencia.
- Investigacion sobre disentanglement de estilo: el adaptador sirve como caso reproducible para estudiar hasta que punto un LoRA de estilo modifica atributos de contenido, con metricas de similitud de estilo, proporcion de contorno y puntuacion de copia.
- Generacion de fondos y texturas decorativas: los patrones folcloricos y los bordes ornamentales aprendidos permiten crear marcos y fondos para presentaciones o material promocional, solicitando explicitamente el borde decorativo.
- Uso educativo o divulgativo sobre ilustracion historica: al estar entrenado con obras de dominio publico y publicarse bajo Apache-2.0, es apto para materiales docentes sobre el movimiento Mir Iskusstva sin problemas de derechos de las imagenes de origen.

## Benchmarks y rendimiento

Evaluacion del autor sobre 40 prompts de prueba, dos semillas cada uno, con el LoRA desactivado y activado. La similitud de estilo se mide de 0 a 1; las ilustraciones originales reservadas de Bilibin obtienen 0.79.

| Metrica | Sin LoRA | Con LoRA | Referencia (originales de Bilibin) |
|---|---|---|---|
| Similitud de estilo | 0.26 | 0.60 | 0.79 |
| Proporcion de contorno | 5 % | 12 % | 11 % |
| Puntuacion de copia maxima (copia si supera 0.5) | 0.25 | 0.34 | No disponible |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el adaptador pesa 0,1 GB y se suma a la memoria necesaria para el modelo base MOSS-Image-Base, no indicada en la model card.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA L40S.
- Ajuste en GPU de consumo: no disponible; depende del modelo base y de la precision de inferencia, datos no publicados.
- Opciones de despliegue: no disponible; el formato safetensors es compatible con cargadores de LoRA de los frameworks de difusion habituales, pero la model card no documenta ninguno concreto.
- Latencia y throughput: no disponible. La configuracion recomendada de 30-50 pasos y CFG 3 sugiere un coste de inferencia moderado-alto dentro del rango tipico de modelos de difusion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MOSS-Image Bilibin Style LoRA | LoRA de estilo sobre DiT | Rango 32 (0,1 GB) | No aplica | Similitud de estilo 0.60 | Apache-2.0 | Hugging Face |
| MOSS-Image Base | Modelo base texto-imagen | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Alternativas de LoRA de estilo para otros modelos de difusion | LoRA de estilo | No disponible | No aplica | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la unica comparacion documentada es frente al propio modelo base sin LoRA.

## Limitaciones y advertencias

- El adaptador a veces anade una marca similar a una firma en una esquina inferior, aprendida de las laminas firmadas de Bilibin; conviene revisar las esquinas antes de usar una imagen. Escribir "no signature" en el prompt aumenta la probabilidad de que aparezca.
- La puntuacion de copia maxima alcanza 0.34 con LoRA (0.25 sin LoRA), por debajo del umbral de 0.5 que el autor define como copia, pero la cercania a las obras de entrenamiento debe vigilarse en usos comerciales.
- El estilo esta entrenado con 62 ilustraciones de un unico autor, por lo que el vocabulario visual es limitado y puede derivar en composiciones repetitivas.
- El conjunto de datos es en su mayoria de tematica folk eslava; otros sujetos pueden no integrarse tan bien en el estilo.
- La model card no documenta sesgos especificos ni idiomas soportados.
- Uso comercial permitido por la licencia Apache-2.0, siempre que se cumplan las condiciones de atribucion y aviso de la licencia; las ilustraciones de entrenamiento son de dominio publico.
- En produccion, fijar la fuerza del LoRA, el numero de pasos y el CFG recomendados para evitar derivas de estilo; no hay datos publicados de estabilidad entre versiones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hkhdair/MOSS-Image-Bilibin-Style-LoRA
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Articulo: Khdair, H., & Rajabitanha, M. (2026). Evaluating Style Disentanglement in Modern DiT Architectures via Vintage Illustration Style LoRAs (Version 1). Zenodo. https://doi.org/10.5281/zenodo.24890287
