# helo-ayush/itantra-models

## Resumen

iTantra Offline Multilingual Model Packs es una coleccion de paquetes de modelos neuronales para reconocimiento de voz (STT) y sintesis de voz (TTS) que funcionan de forma completamente offline en dispositivos Android. Lo desarrolla el autor helo-ayush bajo licencia Apache 2.0 y esta publicado en Hugging Face como un repositorio de 3,5 GB que agrupa los distintos packs por idioma. El objetivo es dotar a aplicaciones moviles de un "transceptor" de voz (escucha y habla) sin dependencia de la nube, pensado explicitamente para comunicaciones de emergencia y escenarios de conectividad limitada.

El sistema no es un unico modelo monolítico, sino un ensamblaje de componentes de AI4Bharat: un Conformer-CTC de 120 millones de parametros para STT, cuantizado a INT8 (unos 188 MB), y un conjunto FastPitch mas vocoder HiFi-GAN en FP16 para TTS (unos 130 MB). Cubre diez idiomas, nueve de ellos indios (hindi, gujarati, marathi, kannada, malayalam, tamil, telugu, odia y bengali) mas ingles en variante india (en-IN).

Su relevancia actual radica en la combinacion de tres factores: despliegue 100% local en movil, cobertura multilingue de idiomas indios poco representados en modelos comerciales y un diccionario universal de 12 intenciones de emergencia para comunicaciones de desastre. El formato de distribucion son ficheros propios `.itantra` acompanados de un `catalogue.json` que el cliente Android consulta para descargar los packs que necesite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STT: Conformer-CTC (AI4Bharat IndicConformer-120M); TTS: FastPitch + vocoder HiFi-GAN |
| Parametros totales | STT: 120 M; TTS: no disponible de forma desagregada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STT en INT8; TTS y vocoder en FP16 |
| Idiomas soportados | hi, gu, mr, kn, ml, ta, te, or, bn, en (todos variante -IN) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX; empaquetado en ficheros `.itantra` con catalogo `catalogue.json` |

## Arquitectura y entrenamiento

El componente de reconocimiento de voz emplea una arquitectura Conformer con cabecera CTC (IndicConformer-120M de AI4Bharat), un diseno que combina convoluciones locales con auto-atencion para capturar tanto patrones acusticos de corto alcance como dependencias temporales largas, adecuado para senal de voz. Se distribuye cuantizado a INT8 para reducir el peso a aproximadamente 188 MB y hacer viable su ejecucion en CPU de movil. El componente de sintesis sigue el esquema clasico en dos etapas: un modelo acustico FastPitch que genera representaciones mel-espectrales y un vocoder HiFi-GAN que las convierte en onda de audio, ambos en FP16 y con un peso conjunto de unos 130 MB.

La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si hubo etapas de ajuste fino, RLHF o DPO. Tampoco se documentan innovaciones propias del autor: el valor anadido del repositorio es la integracion, cuantizacion, empaquetado y distribucion para Android de modelos preexistentes de AI4Bharat, junto con el diccionario de intenciones de emergencia. Cualquier dato sobre horas de audio o tokens de entrenamiento debe considerarse no disponible en la informacion proporcionada.

## Capacidades

- Reconocimiento de voz (STT) offline en diez idiomas: hindi, gujarati, marathi, kannada, malayalam, tamil, telugu, odia, bengali e ingles indio.
- Sintesis de voz (TTS) offline a partir de texto en los mismos idiomas, con pipeline FastPitch + HiFi-GAN.
- Funcionamiento completamente local sin conexion a red, disenado para dispositivos Android.
- Diccionario universal de 12 intenciones de emergencia para comunicaciones de desastre, independiente del idioma.
- Distribucion modular por packs de idioma mediante catalogo remoto (`catalogue.json`) que el cliente descarga bajo demanda.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento; no es un modelo de lenguaje generativo.

## Casos de uso

- Comunicacion de emergencia en zonas sin cobertura: la app captura voz del usuario, la transcribe con el STT y la clasifica contra el diccionario de 12 intenciones de desastre, permitiendo emitir mensajes estructurados sin red.
- Asistencia a personas con discapacidad auditiva o del habla: el TTS lee en voz alta texto introducido por el usuario y el STT transcribe lo que dicen sus interlocutores, todo en el propio dispositivo.
- Atencion ciudadana en zonas rurales de la India: un terminal Android puede atender consultas en la lengua local del usuario (tamil, telugu, bengali, etc.) sin depender de conectividad ni de servicios en la nube.
- Traduccion oral asistida entre ingles indio y lenguas regionales: combinando STT en un idioma y TTS en otro dentro de la misma app para interacciones basicas.
- Kioscos y terminales de servicios publicos desconectados: reconocimiento y sintesis de voz embebidos en hardware de bajo coste con CPU movil, sin coste recurrente de API.
- Educacion y alfabetizacion en lenguas regionales: lectura de textos mediante TTS y dictado mediante STT en escuelas con infraestructura de red limitada.
- Aplicaciones de accesibilidad en movilidad: dictado de notas y lectura de contenido en manos libres, con la ventaja de que los datos de voz no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- STT: aproximadamente 188 MB de pesos en INT8; cabe holgadamente en cualquier Android moderno con 2 GB de RAM o mas.
- TTS (FastPitch + HiFi-GAN): aproximadamente 130 MB en FP16; requiere soporte de operaciones en media precision o conversion a FP32 segun el runtime.
- Repositorio completo: 3,5 GB, pero la descarga es modular por pack de idioma.
- GPU recomendadas: no aplica en el escenario objetivo (movil); en escritorio puede ejecutarse en CPU y, opcionalmente, en GPU consumer (RTX 3060 o superior) mediante ONNX Runtime.
- Cabe en GPU consumer: si, con margen amplio, dado el reducido tamano de los componentes.
- Opciones de despliegue: ONNX Runtime (Android y escritorio), integracion nativa en apps Android mediante los ficheros `.itantra` y el catalogo `catalogue.json`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Despliegue movil offline |
|---|---|---|---|---|---|
| iTantra Model Packs | STT + TTS empaquetados | STT 120 M | 10 (9 indios + en-IN) | Apache 2.0 | Si, disenado para Android |
| AI4Bharat IndicConformer | STT | 120 M | Multiples idiomas indios | No disponible en esta ficha | Posible con cuantizacion propia |
| AI4Bharat Indic-TTS (FastPitch) | TTS | No disponible | Multiples idiomas indios | No disponible en esta ficha | Posible con empaquetado propio |
| Whisper (OpenAI) | STT | 39 M a 1,55 B | ~99 idiomas | MIT | Si en versiones pequenas, pero sin TTS integrado |

La diferencia principal de iTantra frente a los modelos base de AI4Bharat es la integracion, cuantizacion y empaquetado listo para Android, ademas del diccionario de intenciones de emergencia. Frente a Whisper, ofrece TTS en el mismo paquete y mejor cobertura especifica de lenguas indias, pero carece de su amplitud linguistica y de su ecosistema de herramientas.

## Limitaciones y advertencias

- Modelo de voz (STT/TTS), no de lenguaje: no genera texto libre, razona ni ejecuta codigo.
- Cobertura limitada a diez idiomas, todos en variante india; no soporta otras lenguas ni acentos fuera de ese ambito.
- La calidad del STT depende de la cuantizacion INT8, que puede introducir perdida de precision frente al modelo original en FP32.
- El TTS FastPitch + HiFi-GAN ofrece calidad de voz sintetica clasica, por debajo de los sistemas neuronales de difusion actuales.
- No hay datos publicados de benchmarks, WER ni MOS, lo que impide evaluar su rendimiento real frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento comunitario.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base de AI4Bharat empleados.
- Riesgo de sesgo linguistico y dialectal: los corpus de entrenamiento subyacentes no estan documentados en esta ficha.
- El diccionario de 12 intenciones de emergencia es una capa de clasificacion acotada; no sustituye a un sistema de emergencias real ni debe usarse como unico canal en situaciones criticas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/helo-ayush/itantra-models
- Catalogo de packs: https://huggingface.co/helo-ayush/itantra-models/raw/main/catalogue.json
- Patron de descarga de packs: https://huggingface.co/helo-ayush/itantra-models/resolve/main/{tag}-1.0.0.itantra
- AI4Bharat IndicConformer (modelo base STT): no disponible en la informacion proporcionada
- AI4Bharat Indic-TTS (modelo base TTS): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible
