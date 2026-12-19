# genes86/genes86

## Resumen

El repositorio `genes86/genes86` no contiene un modelo de inteligencia artificial, sino una model card de tipo perfil personal. El autor, Enes Gogalic, la utiliza como pagina de presentacion en Hugging Face, con etiquetas `safe4ai` y `profile`.

El contenido describe a su autor como fundador e ingeniero de IA en Safe4AI, empresa centrada en infraestructura de IA soberana, reconocimiento de voz en serbio, datos linguisticos y evaluacion de modelos. No se publican pesos, arquitectura, parametros ni resultados de benchmarks.

La relevancia de esta ficha es, por tanto, documental: sirve para dejar constancia de que la entrada no es un modelo evaluable y para redirigir al lector hacia los proyectos reales del autor (Safe4AI, SafeSuite, Safe Transcriber y los modelos de voz en serbio publicados bajo la organizacion Safe4ai).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la entrada es un perfil, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay ficheros de pesos publicados) |

## Arquitectura y entrenamiento

No disponible. La model card no describe ninguna arquitectura de red neuronal, conjunto de datos de entrenamiento, proceso de ajuste (SFT, RLHF, DPO) ni innovacion tecnica asociada a un modelo concreto.

El unico contenido tecnico del repositorio son referencias a proyectos externos del autor: Safe Transcriber, una aplicacion de transcripcion de voz en serbio implementada en Rust sobre `whisper.cpp` con enfoque local-first, y los modelos y datasets de voz en serbio publicados en la organizacion `Safe4ai` de Hugging Face. Estos proyectos no forman parte del repositorio `genes86/genes86`.

## Capacidades

- La entrada no expone capacidades de inferencia: no hay pesos, configuracion ni pipeline asociado.
- No se declara soporte de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues del repositorio; la model card menciona el serbio como idioma de trabajo del autor en sus proyectos externos.
- No se declara ningun modo especial (thinking mode, vision, audio) para este repositorio.

## Casos de uso

- Localizacion de los proyectos del autor: la model card actua como indice que enlaza a Safe4AI, SafeSuite, Safe Transcriber y la organizacion Safe4ai en Hugging Face, util para quien busque modelos de voz en serbio.
- Evaluacion de proveedores de IA en serbio: las referencias a benchmarks y analisis de errores permiten identificar al autor como contacto para proyectos de evaluacion de ASR en ese idioma.
- Documentacion de identidad en Hugging Face: el repositorio puede citarse como ejemplo de model card de perfil con etiquetas `profile` y `safe4ai`.
- Descubrimiento de datasets en serbio: los enlaces a la organizacion Safe4ai permiten localizar datasets curados para entrenamiento y evaluacion de voz.
- Integracion de transcripcion local: el enlace a Safe Transcriber (Rust + whisper.cpp) es el punto de entrada para quienes necesiten inferencia de voz en dispositivo sin salida a la nube.
- Trazabilidad de autoría: los enlaces a LinkedIn, X, GitHub y correo permiten verificar la autoria de los modelos publicados bajo la organizacion Safe4ai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica para este repositorio. Para los proyectos externos mencionados, Safe Transcriber se apoya en `whisper.cpp`, lo que permite ejecucion local en CPU y GPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No existe un modelo en este repositorio que pueda compararse con alternativas de la misma categoria. Como referencia de la actividad del autor, los proyectos relacionados son:

| Proyecto | Tipo | Enlace |
|---|---|---|
| Safe4AI | Infraestructura de IA y servicios | https://safe4ai.com |
| SafeSuite | Aplicaciones local-first (Safe4private, Safe4wiki) | https://safe4ai.com/products |
| Safe Transcriber | ASR en serbio, Rust + whisper.cpp | no disponible |
| Safe4ai en Hugging Face | Modelos y datasets en serbio | https://huggingface.co/Safe4ai |

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no debe citarse como modelo de IA ni usarse en pipelines de inferencia.
- No hay licencia declarada, por lo que no se puede asumir ningun permiso de uso sobre el contenido.
- No hay ficheros de pesos, configuracion ni tokenizer; cualquier intento de carga fallara.
- Las afirmaciones sobre proyectos (Safe Transcriber, datasets en serbio) son declaraciones del autor en su model card y no estan verificadas en este repositorio.
- Las etiquetas `safe4ai` y `profile` indican uso de perfil, no de modelo; los sistemas de descubrimiento de Hugging Face pueden mostrarlo en busquedas por etiqueta y generar confusion.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de contexto porque no hay modelo que evaluar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/genes86/genes86
- Perfil del autor en Hugging Face: https://huggingface.co/genes86
- Organizacion Safe4ai en Hugging Face: https://huggingface.co/Safe4ai
- Safe4AI: https://safe4ai.com
- Productos SafeSuite: https://safe4ai.com/products
- GitHub de Safe4AI: https://github.com/Safe4ai-com
- LinkedIn del autor: https://www.linkedin.com/in/enesgogalic
- LinkedIn de la empresa: https://www.linkedin.com/company/safe4ai/
- X del autor: https://x.com/themandalorenzo
- Correo de contacto: enes.gogalic@safe4ai.com
