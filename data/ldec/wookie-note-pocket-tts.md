# LDec/wookie-note-pocket-tts

## Resumen

Wookie-note-pocket-tts es un paquete de voces de sintesis de voz (text-to-speech) en formato ONNX cuantizado a int8, publicado por el usuario LDec para la aplicacion Wookie-Note. No se trata de un modelo entrenado desde cero, sino de una redistribucion empaquetada de los modelos Pocket TTS de 6 capas de Kyutai, adaptados para ejecucion totalmente offline en dispositivos moviles mediante ONNX Runtime. El repositorio organiza los artefactos en tres carpetas por idioma (`pl/`, `en/`, `de/`), cada una con el modelo exportado, su tokenizer, la constante BOS y un estado de voz precalculado (`voice_state.cache`).

La relevancia del paquete es practica: elimina la dependencia de servicios en la nube para la funcion "leer en voz alta" de una aplicacion movil. La aplicacion descarga una carpeta, verifica el tamano y el SHA-256 de cada fichero y ejecuta la inferencia localmente, sin enviar texto ni audio a ningun servidor. El repositorio completo ocupa 0,4 GB.

La licencia es CC BY 4.0, heredada de los modelos fuente (kyutai/pocket-tts y shefowl/pocket-tts-polish-6l), lo que permite uso comercial con atribucion. Los idiomas soportados son polaco, ingles y aleman. La model card no documenta el numero de parametros, la longitud de contexto ni los datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS de 6 capas (arquitectura del modelo base kyutai/pocket-tts), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica en `flow_lm_main`, `flow_lm_flow` y `mimi_decoder`; resto de grafos sin cuantizar |
| Idiomas soportados | polaco (pl), ingles (en), aleman (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (con tokenizer, constante BOS y `voice_state.cache` por idioma) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una conversion de formato y cuantizacion de modelos existentes. La carpeta `pl/` deriva de shefowl/pocket-tts-polish-6l, un modelo polaco destilado de kyutai/pocket-tts. Las carpetas `en/` y `de/` corresponden a los modelos ingles y aleman de 6 capas de kyutai/pocket-tts. La exportacion a ONNX sigue el trabajo de KevinAHM/pocket-tts-onnx, y la cuantizacion int8 dinamica se aplica a los tres grafos principales (`flow_lm_main`, `flow_lm_flow` y `mimi_decoder`), lo que sugiere una arquitectura de dos etapas con un decodificador tipo Mimi para la sintesis de audio.

Una innovacion practica del empaquetado es el estado de voz precalculado. En lugar de distribuir el clip de referencia y calcular la representacion del hablante en el dispositivo, el repositorio incluye `voice_state.cache` ya computado, de modo que la inferencia arranca directamente con la voz fijada. Las voces originales proceden de VCTK (hablante p360, "Michael"), de CML-TTS (hablantes alemanes 8769 y 4730, grabaciones de LibriVox en dominio publico) y de kyutai/tts-voices (Alba MacKenna). No se documentan en la model card el volumen de datos de entrenamiento, la composicion del corpus ni si hubo RLHF o DPO en los modelos originales.

## Capacidades

- Sintesis de voz a partir de texto en polaco, ingles y aleman, con una voz fija por fichero de estado.
- Ejecucion totalmente offline en el dispositivo mediante ONNX Runtime, sin llamadas a red durante la inferencia.
- Voces multiples por idioma: en ingles, la voz por defecto (p360) y `voice-alba.cache`; en aleman, la voz por defecto y `voice-cml8769.cache` y `voice-cml4730.cache`.
- Verificacion de integridad integrada en el flujo de la aplicacion: comprobacion de tamano y SHA-256 de cada fichero antes de ejecutar.
- Salida de audio contenida en la aplicacion: Wookie-Note no exporta el audio generado.
- No soporta tool calling, function calling, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectura en voz alta offline en aplicaciones moviles: la aplicacion descarga la carpeta del idioma y sintetiza el texto con ONNX Runtime en el propio telefono, sin conexion y sin enviar contenido a terceros.
- Accesibilidad para personas con discapacidad visual: integracion de la funcion de lectura en un lector de pantalla o app de notas, con voces en tres idiomas y verificacion de integridad de los ficheros descargados.
- Aplicaciones de notas personales con privacidad estricta: al no salir el texto del dispositivo, encaja en escenarios con requisitos de confidencialidad (diarios, notas medicas, documentacion interna).
- Aprendizaje de idiomas: reproduccion de texto en polaco, ingles o aleman con voces nativas para practicar pronunciacion y comprension auditiva.
- Distribucion de contenido empaquetado en apps de escritorio o moviles con recursos limitados: el tamano de 0,4 GB y la cuantizacion int8 permiten incluir el paquete en instalaciones locales sin infraestructura de servidores TTS.
- Prototipado de interfaces de voz en entornos sin conectividad: desarrollo de asistentes o demos que necesitan sintesis de voz en campo, aviones o redes aisladas.
- Sustitucion de APIs TTS de pago en productos con volumen alto: al ejecutarse en el dispositivo, se elimina el coste por caracter y la latencia de red, a cambio de asumir el coste computacional local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el paquete esta disenado para ejecucion en CPU movil via ONNX Runtime, no para GPU.
- GPU recomendadas: no aplica para el caso de uso previsto (on-device). No se documentan requisitos de GPU.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: ONNX Runtime (objetivo principal, en telefono); la exportacion a ONNX permite en teoria otros runtimes compatibles, pero no se documentan.
- Latencia y throughput: no disponibles. La cuantizacion int8 de los grafos principales sugiere una reduccion de memoria y un aumento de velocidad frente al modelo en punto flotante, pero no se aportan cifras.
- Almacenamiento: 0,4 GB para el repositorio completo; cada carpeta de idioma se descarga por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| LDec/wookie-note-pocket-tts | no disponible (6 capas) | no disponible | pl, en, de | CC BY 4.0 | ONNX int8 | On-device, offline |
| kyutai/pocket-tts | no disponible (6 capas) | no disponible | en, de (segun este paquete) | CC BY 4.0 | PyTorch | Modelo base |
| shefowl/pocket-tts-polish-6l | no disponible (6 capas) | no disponible | pl | CC BY 4.0 | PyTorch | Destilado para polaco |
| KevinAHM/pocket-tts-onnx | no disponible | no disponible | no disponible | no disponible | ONNX | Exportacion de referencia |

La comparativa se limita a la familia Pocket TTS porque la informacion disponible no incluye datos de modelos TTS alternativos (parametros, contexto o benchmarks) que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta numero de parametros, contexto, datos de entrenamiento ni benchmarks; la evaluacion de calidad queda en manos del usuario.
- Solo cubre tres idiomas (polaco, ingles y aleman); no hay soporte para castellano ni otros idiomas.
- Cada fichero de voz fija un hablante concreto; no se documenta soporte para clonacion o seleccion dinamica de voz mas alla de los ficheros incluidos.
- Los autores originales prohiben el uso para suplantacion de identidad o clonacion de voz sin consentimiento explicito y legal, y presentar el audio generado como grabacion real de una persona.
- Riesgo de alucinacion o artefactos en la sintesis: no se documentan tasas de error, inteligibilidad ni pruebas perceptuales (MOS).
- La licencia CC BY 4.0 exige atribucion a los autores originales (Kyutai, shefowl, CML-TTS, VCTK, Alba MacKenna) en cualquier uso o redistribucion.
- El paquete depende de la integridad de los ficheros: la aplicacion verifica SHA-256, pero el usuario debe confiar en el repositorio de origen para la cadena de custodia.
- No se documenta el comportamiento con textos muy largos ni la gestion de pausas, numeros o siglas en cada idioma.

## Enlaces

- Repositorio del modelo: https://huggingface.co/LDec/wookie-note-pocket-tts
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Modelo polaco destilado: https://huggingface.co/shefowl/pocket-tts-polish-6l
- Exportacion ONNX de referencia: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Dataset CML-TTS: https://huggingface.co/datasets/ylacombe/cml-tts
- CML-TTS en OpenSLR: https://www.openslr.org/146/
