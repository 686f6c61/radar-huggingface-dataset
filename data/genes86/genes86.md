# genes86/genes86

## Resumen

El repositorio `genes86/genes86` no contiene un modelo de aprendizaje automatico, sino una model card de tipo perfil personal. El autor, Enes Gogalic, se presenta como fundador e ingeniero de IA en Safe4AI, una empresa centrada en infraestructura de IA soberana y aplicaciones de inferencia local. El contenido describe su actividad profesional en reconocimiento de voz (ASR) para serbio, diseno de benchmarks, curacion de datos linguisticos y desarrollo de aplicaciones local-first.

No se proporciona informacion sobre arquitectura, parametros, contexto, licencia ni pesos. No hay pipeline asociado, no consta licencia, no se declaran idiomas soportados y el numero de descargas y likes es cero. Creado y actualizado el 13 de diciembre de 2026 con apenas once segundos de diferencia, el repositorio parece un placeholder o una pagina de presentacion dentro de Hugging Face, no un artefacto desplegable.

Por tanto, esta ficha documenta la ausencia de un modelo tecnicamente evaluable y recoge unicamente los datos verificables del repositorio y de la model card. Cualquier uso en produccion requeriria localizar los modelos reales del autor en la organizacion Safe4ai, no en este identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona serbio como area de trabajo del autor) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se listan archivos de pesos) |

## Arquitectura y entrenamiento

No disponible. La model card no describe ninguna arquitectura de red, dataset de entrenamiento, numero de tokens, procesos de RLHF o DPO, ni innovaciones tecnicas. El texto es una biografia profesional que enumera lineas de trabajo: reconocimiento de voz para serbio, transcripcion verbatim, diseno de benchmarks, analisis de errores y datos linguisticos curados.

Los proyectos citados incluyen Safe4AI (infraestructura de IA soberana), SafeSuite con aplicaciones como Safe4private y Safe4wiki, y Safe Transcriber, una herramienta de transcripcion local en Rust sobre whisper.cpp. Ninguno de estos proyectos se distribuye a traves de este repositorio.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision para este repositorio.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues del modelo; la model card solo indica el serbio como foco del trabajo del autor.
- No se declara modo thinking, vision, audio ni ninguna capacidad especial.
- El unico contenido funcional descrito es externo al repositorio: ASR para serbio y evaluacion de modelos.

## Casos de uso

- Evaluacion de proveedores de ASR en serbio: la experiencia declarada del autor en diseno de benchmarks y analisis de errores permitiria construir conjuntos de prueba verbatim para comparar sistemas, aunque este repositorio no aporta artefactos para ello.
- Transcripcion local de audio en serbio: mediante el proyecto Safe Transcriber (Rust + whisper.cpp) citado en la model card, orientado a inferencia en dispositivo sin envio de datos a la nube.
- Despliegue de asistentes sobre documentacion interna: a traves de Safe4wiki, aplicacion local-first mencionada por el autor, sin que este repositorio incluya pesos ni configuracion.
- Infraestructura de IA soberana: Safe4AI se presenta como proveedor de infraestructura y inteligencia especializada, relevante para organizaciones con requisitos de residencia de datos.
- Curacion de datos linguisticos para serbio: la model card menciona datasets curados para entrenamiento y evaluacion, alojados en la organizacion Safe4ai de Hugging Face.
- Auditoria de model cards y documentacion tecnica: el enfasis del autor en model cards rigurosas puede servir de referencia metodologica, no como modelo ejecutable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos en el repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para este repositorio; la model card menciona whisper.cpp como base de Safe Transcriber, lo que sugiere despliegue local en CPU o GPU para ASR, pero sin especificaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo funcional, por lo que no existe una categoria de comparacion. Como referencia del ecosistema de ASR serbio podrian citarse modelos Whisper de OpenAI o variantes fine-tuneadas, pero no se dispone de datos en la informacion proporcionada para establecer una comparativa con este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador, configuracion ni pipeline; no es utilizable para inferencia.
- No consta licencia, lo que impide determinar condiciones de uso comercial o redistribucion.
- No se declaran idiomas soportados ni sesgos conocidos del modelo.
- No hay informacion sobre riesgo de alucinacion, limites de contexto o comportamiento en produccion.
- Creado y actualizado con once segundos de diferencia y sin descargas ni likes, el repositorio tiene apariencia de placeholder o pagina de perfil.
- La model card incluye emojis y enlaces personales; debe tratarse como material biografico, no como documentacion tecnica de un artefacto.
- Cualquier evaluacion real del trabajo del autor debe dirigirse a la organizacion Safe4ai en Hugging Face, no a este identificador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/genes86/genes86
- Perfil del autor en Hugging Face: https://huggingface.co/genes86
- Organizacion Safe4ai en Hugging Face: https://huggingface.co/Safe4ai
- Sitio de Safe4AI: https://safe4ai.com
- Productos de Safe4AI: https://safe4ai.com/products
- LinkedIn del autor: https://www.linkedin.com/in/enesgogalic
- X del autor: https://x.com/themandalorenzo
- GitHub de Safe4AI: https://github.com/Safe4ai-com
- LinkedIn de la empresa: https://www.linkedin.com/company/safe4ai/
- Correo de contacto: enes.gogalic@safe4ai.com
