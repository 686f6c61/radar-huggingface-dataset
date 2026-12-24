# abbuibuibui/YuminaErneaBelfast-Lora

## Resumen

Yumina Ernea Belfast (In Another World With My Smartphone) — AutismMix Pony Character LoRA es un adaptador LoRA de personaje, de caracter no oficial, entrenado sobre el modelo base AutismMix Pony (familia SDXL). Lo publica el usuario abbuibuibui en Hugging Face y sirve para generar imagenes consistentes del personaje Yumina Ernea Belfast (pelo largo rubio, un ojo azul y otro verde, adornos dorados en el pelo) en estilos anime, incluyendo expresiones y variantes de vestuario. No es un modelo de lenguaje: es un peso adicional (unos 456 MB el archivo recomendado) que se carga sobre el checkpoint SDXL/Pony correspondiente mediante `diffusers`.

El repositorio pesa 3,2 GB y contiene varias versiones de entrenamiento (E1–E7). En el momento de la consulta solo estan presentes los pesos de la linea AutismMix Pony; el autor advierte que los archivos para WAI/Illustrious y MOSS-Image se anadiran mas adelante y que estos pesos no deben cargarse sobre Illustrious ni MOSS. Su relevancia es acotada: es un LoRA de personaje de nicho, sin descargas ni likes registrados, util para quien necesite reproducir la apariencia del personaje en flujos SDXL/Pony.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (checkpoint base AutismMix Pony; estilos Anime/Pony) |
| Parametros totales | no disponible (LoRA de rango 64 / alpha 32; el archivo recomendado pesa 456 499 780 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (en las etiquetas del repositorio) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (archivo `autism_pony/yumina_ernea_belfast-000006.safetensors`) |

## Arquitectura y entrenamiento

Se trata de una LoRA (Low-Rank Adaptation) para modelos de difusion de la familia SDXL, aplicada sobre el modelo base AutismMix Pony. El entrenamiento se especifica con 63 imagenes fijas (stills), 2 repeticiones, 7 epochs, rango 64 y alpha 32, con un total de 308 pasos del optimizador. Las leyendas (captions) son prosa en lenguaje natural, sin token especifico para describir la ropa: el vestuario se indica en el prompt.

El repositorio expone varias versiones del entrenamiento: `yumina_ernea_belfast-000001` a `000006` corresponden a E1–E6, y el archivo sin numerar `autism_pony/yumina_ernea_belfast.safetensors` corresponde a E7. El autor recomienda la version **E6 a escala 1.0** (SHA-256: `54b1822cdb974c49b73381cdda2168e5bff7f51f1fa16a27e6d111be62821b72`), desaconsejando usar el archivo E7. No se detallan datos de RLHF/DPO ni decodificacion especulativa, al tratarse de un adaptador de generacion de imagenes.

## Capacidades

- Generacion de imagenes anime del personaje Yumina Ernea Belfast con atributos verificados: pelo largo rubio, ojo azul, ojo verde, adornos dorados en el pelo.
- Inyeccion del personaje mediante el token disparador (trigger) `yumina_ernea_belfast` precedido de los prefijos de calidad Pony (`score_9, score_8_up, score_7_up, source_anime, ...`).
- Reproduccion de expresiones concretas como cara calmada, perfil, ojos cerrados (en ese caso se omiten los colores de ojos en el prompt).
- Variantes de vestuario (chaqueta morada con lazo azul) descritas en el prompt, sin token de vestuario independiente.
- Estilos de encuadre (primer plano / close-up, plano general) controlables por prompt.
- Capacidades multilingues solo a nivel de documentacion de la model card (ingles y chino); no implican generacion de texto.
- No aplica tool calling ni agentes: es un modelo de difusion sin capacidades de razonamiento o codigo.

## Casos de uso

- **Ilustraciones consistentes de personaje para clips o novelas**: cargar E6 a 1.0 sobre AutismMix Pony y usar el prompt de disparo para generar retratos repetibles del personaje con la misma apariencia (cabello, ojos heterocromaticos y ornamentos dorados).
- **Renderizacion de varia expresiones para storyboards**: generar primer plano calmado, perfil y ojos cerrados para cubrir distintas escenas sin cambiar el modelo base, modificando solo las claves del prompt.
- **Ficha de personaje para juegos o proyectos creativos**: producir imagenes referencia del personaje para fichas de diseno y hojas de estilo, ajustando el encuadre y la ropa en el prompt.
- **Generacion de fan art personalizado**: construir prompts con escenas interiores o describiendo vestuario distinto (chaqueta morada y lazo azul) manteniendo la apariencia facial.
- **Prototipado rapido en diffusers**: integrar el LoRA en pipelines de `diffusers` para iterar sobre imagenes del personaje en resolución 832×1216 con Euler a, 24 pasos, CFG 6 y CLIP skip 2.
- **Experimentacion de controller/fine-tuning**: usar el adaptador como punto de partida para entrenar variantes de personaje o combinar con otros LoRA de la misma linea Pony, siempre respetando la compatibilidad del base AutismMix Pony.
- **Validacion de calidad con prompt negativo Pony**: aplicar el negativo recomendado (`source_pony, source_furry, monochrome, greyscale, extra person, 1boy, male, ...`) para filtrar resultados fuera de estilo, aunque la model card solo expone 5 imagenes de muestra como showcase, no una matriz de evaluacion completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye 5 imagenes de muestra de la version E6 (cara calmada, perfil, ojos cerrados, chaqueta de arriba y chaqueta de cuerpo entero), renderizadas en AutismMix Confetti con parametros `832×1216`, Euler a, 24 pasos, CFG 6 y CLIP skip 2. No hay metricas cuantitativas de fidelidad, FID, CLIP score ni comparaciones con otros LoRA.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita en la model card. El archivo recomendado de LoRA pesa aproximadamente 456 MB; la memoria final dependera del checkpoint base SDXL que se cargue. El repositorio completo ocupa 3,2 GB.
- **GPU recomendadas**: no disponibles en la informacion proporcionada para el adaptador de forma especifica; depende del checkpoint base SDXL/Pony empleado.
- **Cabe en consumer GPU**: no disponible de manera explicita; al ser un LoRA sobre SDXL, la viabilidad dependera de la VRAM del base (dato no indicado en la model card).
- **Opciones de despliegue**: `diffusers` (indicado como `library_name` del repositorio); no se mencionan alternativas como vLLM, llama.cpp, Ollama ni TGI (son aplicaciones de LLM, no aplican a este modelo de difusion).
- **Latencia y throughput**: no disponibles. Los parametros de muestreo usados en las muestras son 24 pasos, CFG 6, CLIP skip 2, Euler a, resolución 832×1216.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia contextual de la misma linea, el propio autor indica la existencia de futuras variantes en el repositorio (WAI/Illustrious y MOSS-Image, aun no presentes) y otros LoRA de la linea AutismMix Pony, pero no se aportan datos numericos de parametros, contexto ni rendimiento para ninguno de ellos.

| Modelo | Base | Licencia | Disponibilidad |
|---|---|---|---|
| YuminaErneaBelfast-Lora (estado actual) | AutismMix Pony (SDXL) | creativeml-openrail-m | Repo publico, solo linea AutismMix Pony |
| Variantes WAI/Illustrious del mismo autor | No disponible (pendiente) | No disponible | Anunciadas, no presentes |
| Variantes MOSS-Image del mismo autor | No disponible (pendiente) | No disponible | Anunciadas, no presentes |

## Limitaciones y advertencias

- **Compatibilidad estricta con el base**: los pesos actuales son solo para AutismMix Pony; el autor advierte explicitamente de no cargarlos sobre Illustrious ni MOSS.
- **State del repositorio**: las variantes WAI/Illustrious y MOSS-Image estan anunciadas pero no disponibles todavia; el tamaño de 3,2 GB del repo corresponde a las distintas versiones E1–E7.
- **Archivo no recomendado**: el archivo sin numerar corresponde a E7 y no es la version recomendada; el uso indicado es E6 a 1.0.
- **Naturaleza fan-made**: derivado no oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- **Licencia**: creativeml-openrail-m impone restricciones para uso comercial; conviene revisar las condiciones antes de producir con fines comerciales.
- **Evaluacion limitada**: solo se muestran 5 imagenes de showcase; no hay evaluacion sistematica del comportamiento con prompts fuera del conjunto de entrenamiento.
- **Alucinacion / fidelidad visual**: al ser un LoRA de personaje entrenado con 63 imagenes, no se garantiza consistencia del personaje ante encuadres, poses o vestuario muy distintos a los vistos en entrenamiento.
- **Idiomas y prompts**: la model card esta en ingles y chino, pero las leyendas de entrenamiento son en prosa inglesa; usar prompts en otros idiomas no esta documentado.
- **Sin datos de sesgo ni de seguridad**: la model card no incluye analisis de sesgos ni notas sobre contenido sensible.
- **Datos no disponibles**: no hay informacion sobre cuantizacion, formato GGUF, latencia ni GPU recomendadas.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/YuminaErneaBelfast-Lora
- Model card en ingles: https://huggingface.co/abbuibuibui/YuminaErneaBelfast-Lora (README del repositorio)
- Model card en chino: `README_zh.md` dentro del repositorio
- Imagenes de showcase: `./showcase_autism_pony/01_face_calm.png` a `05_standing_jacket.png` en el repositorio
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
