# apptor/apptor-tiny-tts-at

## Resumen

apptor-tiny-tts-at es un modelo de texto a voz (TTS) en aleman de tamano reducido, desarrollado por apptor y distribuido bajo licencia Apache-2.0. Resuelve un problema concreto: la mayoria de voces TTS en aleman suenan a aleman estandar (Hochdeutsch), mientras que este modelo permite ajustar un acento austriaco mediante un parametro continuo (`accent`) que va de 0 (Hochdeutsch) a 1.0 (austriaco) y hasta 1.6 como maximo util.

El modelo tiene 4,5 millones de parametros y se exporta en un unico fichero ONNX de 21 MB, con dos voces sinteticas (M2 masculina y F2 femenina) a 24 kHz. Su diseno esta pensado para ejecutarse en CPU y directamente en el navegador con ONNX Runtime Web, sin eSpeak y sin servidor, lo que lo hace adecuado para aplicaciones ligeras donde modelos TTS grandes no encajan.

La version publicada es v0.2, una vista previa temprana entrenada en una sola GPU sobre grabaciones austriacas de Mozilla Common Voice. El propio autor advierte de que el acento es todavia suave y no aparece en todas las palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (arquitectura de n4ze3m) con filtro vocoder Vocos; G2P separado (conv + BiGRU + CTC) |
| Parametros totales | 4,5 M (modelo de voz); el G2P ocupa unos 12 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; maximo 512 tokens de fonemas por llamada, con division por frases en `speak.py` y `apptor-tts.js` |
| Tipos de cuantizacion | ONNX int8 en el vocoder (`apptor-vocos-de.int8.onnx`); el resto en ONNX estandar |
| Idiomas soportados | de (aleman), con variante austriaca ajustable |
| Licencia | Apache-2.0 (vocos: MIT) |
| Formato de pesos | ONNX (`.onnx` + `.json`) |

## Arquitectura y entrenamiento

El modelo parte de `apptor-tiny-tts`, un modelo aleman construido sobre la arquitectura tiny-voca de n4ze3m (el autor aclara que no se trata de una version oficial de tiny-voca). La cadena completa consta de tres piezas: un front end de texto alemán (`tinyvoca/`) que normaliza numeros, fechas, horas y tokens; un modelo G2P (`apptor-g2p-de.onnx`, convolucional + BiGRU + CTC) que convierte letras en fonemas y sustituye a eSpeak NG; y el modelo de voz, que transforma fonemas en audio a 24 kHz y usa un vocoder Vocos ajustado a las dos voces sinteticas.

El ajuste de acento se hizo durante 24.000 pasos en una RTX 5060 Ti con 8.208 grabaciones austriacas de Mozilla Common Voice (CC0), junto a las dos voces sinteticas. La v0.2 anadio 10.000 pasos mas en una RTX 3090 usando solo los 26 hablantes valorados como mas claramente austriacos. Los hablantes austriacos aportan el estilo (pronunciacion y melodia) mientras el timbre permanece en F2 o M2. Las voces son sinteticas, generadas con Qwen3-TTS (Apache-2.0), no clones de personas reales, y todos los hablantes reales fueron eliminados del modelo exportado. El G2P aprendio las lecturas de eSpeak NG de unas 480.000 palabras, con un 98 % de coincidencia en datos reservados.

## Capacidades

- Sintesis de voz a 24 kHz en aleman con dos voces sinteticas (M2 masculina, F2 femenina).
- Control continuo de acento austriaco mediante el parametro `accent` (0 a 1.6).
- Control de velocidad, tono (`pitch_shift`) y rango de tono (`pitch_range`).
- Normalizacion de texto aleman: numeros, fechas, horas y tokens.
- Lecturas austriacas especificas cuando el acento esta activo (Kaffee, Tabak, Mathematik, Chemie, China, entre otras).
- Ejecucion en CPU y en navegador mediante ONNX Runtime Web, sin servidor ni eSpeak.
- Integracion en Python con `speak.py` (`onnxruntime`, `numpy`, `num2words`).
- Complemento para asistentes de voz completos (escuchar, decidir, hablar) via flash-voice.

## Casos de uso

- Locucion web en aplicaciones ligeras: el modelo se incluye como modulo ES (`apptor-tts.js`) y sintetiza en el cliente con `voice.speak(texto, {voice, accent})`, sin enviar texto a un servidor y con unos 50 MB de descarga inicial en cache del navegador.
- Aplicaciones de accesibilidad en navegador: lectura de contenido en aleman para usuarios con discapacidad visual o de lectura, ejecutando la sintesis en el dispositivo y evitando dependencias externas.
- Prototipos de asistentes de voz en Python: con `speak.py` se convierte texto en audio en un script local sin GPU, util para bots internos o demos que necesitan salida de voz en aleman.
- Contenido para audiencias austriacas: ajustar `accent` entre 0 y 1.0 permite generar locuciones locales en anuncios, menus de voz o tutoriales donde el aleman estandar resulta forastero.
- Integracion en asistentes de voz completos: el repositorio flash-voice documenta el uso de este modelo como etapa de habla dentro de un asistente que escucha, decide y responde.
- Pruebas de interfaz sin red: la carpeta `web/` incluye un servidor local (`web/serve.py`) para desplegar el modelo en entornos air-gapped o con requisitos de privacidad, dado que los datos no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un 98 % de coincidencia del G2P con las lecturas de eSpeak NG en datos reservados, pero no aporta metricas de calidad TTS (como MOS) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el modelo es de 4,5 M de parametros y un fichero ONNX de 21 MB, por lo que no requiere VRAM; funciona en CPU.
- GPU recomendadas: no es necesario GPU; el autor entreno en RTX 5060 Ti y RTX 3090, pero la inferencia es CPU.
- Cabida en GPU de consumo: si, aunque no es necesario; con aceleracion ONNX puede usarse cualquier GPU compatible con ONNX Runtime.
- Despliegue: ONNX Runtime Web (navegador, con cabeceras COOP/COEP para usar varios nucleos), `onnxruntime` en Python, y cualquier servidor web estatico para la demo. No hay indicacion de soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el primer acceso en navegador descarga unos 50 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apptor-tiny-tts-at | 4,5 M | 512 tokens de fonemas por llamada | Aleman (variante austriaca) | Apache-2.0 | Hugging Face y demo web |
| apptor/Erdapfel-TinyVoca | no disponible | no disponible | Aleman (variante austriaca) | CC BY 4.0 | Hugging Face |
| apptor-tiny-tts | no disponible | no disponible | Aleman | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento o calidad entre estos modelos en la informacion proporcionada. La model card indica que Erdapfel-TinyVoca incorpora 74 voces y un acento austriaco mas marcado, mientras apptor-tiny-tts-at se ofrece como alternativa Apache-2.0 mas ligera con dos voces sinteticas.

## Limitaciones y advertencias

- Version v0.2 temprana: el propio autor indica que el acento es todavia suave y no aparece en todas las palabras.
- El parametro `accent` deja de funcionar por encima de 1.6.
- Maximo de 512 tokens de fonemas por llamada; los textos largos se dividen por frases, lo que puede introducir pausas.
- Solo dos voces sinteticas; no permite clonado de voz real.
- Sin evaluacion de sesgos ni de calidad subjetiva (MOS) publicada.
- No requiere cabeceras COOP/COEP en el servidor para funcionar, pero sin ellas solo se usa un nucleo.
- Abrir `index.html` con `file://` no funciona; es necesario servir el contenido por HTTP.
- Idoneo para aplicaciones ligeras; para calidad de estudio o usos profesionales de locucion seria necesario evaluar modelos mayores.

## Enlaces

- https://huggingface.co/apptor/apptor-tiny-tts-at
- https://huggingface.co/spaces/apptor/apptor-tiny-tts-at (demo web)
- https://huggingface.co/apptor/apptor-tiny-tts (modelo base)
- https://huggingface.co/apptor/Erdapfel-TinyVoca (variante con 74 voces)
- https://github.com/n4ze3m/tiny-voca (arquitectura tiny-voca)
- https://github.com/gemelo-ai/vocos (vocoder Vocos)
- https://github.com/ViktorsGitUser/flash-voice (asistente de voz)
- https://tiny-tts.apptor.at (sitio del autor)
- https://x.com/apptor_at (contacto del autor)
- https://commonvoice.mozilla.org (dataset Mozilla Common Voice)
- https://onnxruntime.ai (ONNX Runtime)
