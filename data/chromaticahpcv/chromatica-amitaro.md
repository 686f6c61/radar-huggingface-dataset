# ChromaticaHPCV/Chromatica-Amitaro

## Resumen

Chromatica-Amitaro es un modelo de conversion de voz (voice conversion) publicado en Hugging Face por el usuario ChromaticaHPCV. Se trata de un preset de voz empaquetado para Chromatica v2 HPCV, una herramienta de cambio de voz con IA en tiempo real. El modelo no es un modelo de lenguaje ni un transformer generativo de texto: su funcion es transformar una senal de voz de entrada en la voz objetivo del preset, empleando materiales de voz de amitaro.net como base de entrenamiento.

El repositorio tiene un tamano de 1,1 GB y contiene tres ficheros: el modelo de voz en formato propietario `.hpcv`, un fichero `Content Index` en formato `.bin` y un JSON de correspondencia entre ambos. El formato `.hpcv` es exclusivo de Chromatica v2 HPCV y no puede cargarse en otras herramientas como RVC, lo que limita su uso al ecosistema de dicha aplicacion.

La relevancia de esta ficha es acotada: no se dispone de informacion sobre arquitectura, parametros, contexto ni datos de entrenamiento, y el modelo esta sujeto a una licencia especifica de uso restringido derivada de los terminos de amitaro.net. Es un artefacto de inferencia empaquetado, no un modelo abierto reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de conversion de voz, formato propietario `.hpcv`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la voz objetivo es de habla japonesa, segun el origen de los materiales) |
| Licencia | `amitaro-voice-terms` (licencia `other`, enlazada a https://amitaro.net/voice/voice_rule/) |
| Formato de pesos | `.hpcv` (propietario), `.bin` (Content Index), `.json` (metadatos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la model card. El fichero distribuido es un artefacto de inferencia en formato `.hpcv`, propio de Chromatica v2 HPCV, acompanado de un indice de contenido y un JSON de correspondencia. No se detallan el numero de parametros, la composicion del dataset ni el proceso de entrenamiento.

Lo unico documentado es el origen de los datos de voz: materiales de la voz de amitaro.net. El autor declara explicitamente que el modelo no fue creado por amitaro.net ni por la persona titular de esa voz, sino por un tercero (ChromaticaHPCV) a partir de dichos materiales. No hay informacion sobre tecnicas de entrenamiento, fine-tuning, RLHF ni innovaciones de decodificacion.

## Capacidades

- Conversion de voz en tiempo real dentro de Chromatica v2 HPCV: transforma la voz del usuario en la voz del preset Amitaro.
- Uso como preset preinstalado: el instalador descarga el modelo desde un commit fijado y verifica su integridad mediante SHA-256.
- Integracion exclusiva con el ecosistema Chromatica HPCV; no es cargable por RVC ni por otras herramientas de conversion de voz.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Cambio de voz en directo para streaming: el preset permite a un creador emitir con la voz Amitaro dentro de Chromatica v2 HPCV, con la latencia propia de la herramienta de tiempo real.
- Produccion de videos con voz sintetica: util para doblaje o narracion donde se requiera una voz concreta, siempre que se respete la obligacion de credito `Voice materials: amitaro.net`.
- Prototipado de personajes para contenido de entretenimiento: el preset sirve como voz base para un personaje dentro de un flujo de produccion que use Chromatica v2 HPCV.
- Pruebas de integracion del instalador: el modelo permite verificar el flujo de descarga por commit fijado y la comprobacion SHA-256 del instalador de Chromatica.
- Demostraciones tecnicas de conversion de voz en tiempo real: util para evaluar la calidad del motor HPCV con una voz de referencia conocida.
- Uso educativo o de investigacion sobre conversion de voz: limitado a entornos que acepten la licencia `amitaro-voice-terms` y el formato propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta dentro de Chromatica v2 HPCV y no se documentan requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente mediante Chromatica v2 HPCV; no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de texto).
- Latencia y throughput: no disponibles; la model card menciona que la herramienta anfitriona es un cambiador de voz en tiempo real, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chromatica-Amitaro | Conversion de voz (preset) | `.hpcv` propietario | `amitaro-voice-terms` | Solo dentro de Chromatica v2 HPCV |
| Modelos RVC | Conversion de voz | `.pth` / `.index` | Variable segun autor | Ecosistema RVC |
| Modelos So-VITS-SVC | Conversion de voz | `.pth` / `.json` | Variable segun autor | Ecosistema So-VITS-SVC |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita al formato, la licencia y el ecosistema de despliegue.

## Limitaciones y advertencias

- Licencia restrictiva: el uso esta limitado a los terminos de amitaro.net (https://amitaro.net/voice/voice_rule/); no es una licencia de codigo abierto.
- Obligacion de credito: cualquier publicacion de la voz convertida (videos, directos, etc.) requiere la mencion `Voice materials: amitaro.net`.
- Prohibicion de redistribucion: no se permite redistribuir los ficheros del modelo por separado ni reutilizarlos para otros fines distintos del preset de Chromatica v2 HPCV.
- Formato propietario: el `.hpcv` no es cargable por RVC ni por otras herramientas, lo que impide su portabilidad.
- Falta de transparencia tecnica: no se publican arquitectura, parametros, dataset ni evaluaciones, lo que impide auditar sesgos o calidad.
- Riesgo de uso indebido de la voz: al tratarse de una voz concreta de una persona real (amitaro.net), existe riesgo de suplantacion si se usa fuera de los terminos permitidos.
- Idiomas: no se documenta soporte multilingue; los materiales de voz son de origen japones.
- Sin datos de alucinacion o sesgo: no aplica en el sentido de modelos de texto, pero no hay evaluaciones de fidelidad de la conversion.

## Enlaces

- Hugging Face: https://huggingface.co/ChromaticaHPCV/Chromatica-Amitaro
- Terminos de uso de la voz: https://amitaro.net/voice/voice_rule/
- Sitio de amitaro.net: https://amitaro.net/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
