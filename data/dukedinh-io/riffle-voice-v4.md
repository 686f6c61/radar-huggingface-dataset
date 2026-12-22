# dukedinh-io/riffle-voice-v4

## Resumen

Riffle Voice v4 es un paquete de voces neuronales de síntesis de voz (text-to-speech) desarrollado por dukedinh-io (Dinh Viet Viet Duc) para la aplicación Riffle: Tactile Book Reader. Incluye tres voces Piper VITS cuantizadas a INT8 en formato ONNX a 22,05 kHz: dos en vietnamita (`vi_linh_literary_v4`, femenina del norte, y `vi_minh_narrator_v4`, masculina grave) y una en inglés (`en_clara_literary_v4`, femenina literaria de EE. UU.). El objetivo es ofrecer narración de libros 100 % privada y offline en Android e iOS, con un requisito mínimo de 3 GB de RAM.

El modelo resuelve un problema concreto de licenciamiento y privacidad: evita cualquier dependencia de eSpeak-NG (GPLv3) sustituyéndola por lexicones fonéticos propios (6.873 sílabas vietnamitas generadas por reglas IPA y 124.917 entradas inglesas derivadas de CMUdict con BSD-2-Clause). El repositorio ocupa 0,1 GB y cada voz pesa entre 18,6 y 19,3 MB en INT8, lo que lo hace adecuado para dispositivos móviles.

Es relevante ahora porque demuestra que es posible empaquetar TTS neuronal multilingüe con licencias permisivas y sin binarios GPL en producción móvil, un punto crítico para desarrolladores que distribuyen aplicaciones comerciales en tiendas de aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (variational inference with adversarial learning for end-to-end TTS), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | cc-by-4.0-fpt-public-bsd2-mit-pd (paquete multicomponente: CC BY 4.0, FPT Public License, BSD-2-Clause, MIT y dominio publico) |
| Formato de pesos | ONNX (INT8) + configuracion `.onnx.json` + lexicones foneticos JSON |

## Arquitectura y entrenamiento

Cada voz sigue la arquitectura Piper VITS, un modelo end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial durante el entrenamiento, con salida a 22,05 kHz. Las tres voces se exportan a ONNX cuantizado a INT8, lo que reduce el tamaño a unos 18-19 MB por voz.

Los datos de entrenamiento varían por voz. `vi_linh_literary_v4` parte de VAIS-1000 (CC BY 4.0, DOI 10.21227/H2B887) a través del checkpoint `vi_VN-vais1000-medium` de Rhasspy Piper, con base en NVIDIA Hi-Fi TTS (lector 92, OpenSLR 109). `vi_minh_narrator_v4` se afina sobre el clúster de un único hablante masculino de estudio extraído de FOSD Male Speech Dataset (1.008 enunciados, 59,4 dB de SNR medio; FPT Public License + CC BY 4.0), partiendo del mismo checkpoint `vais1000-medium`. `en_clara_literary_v4` se basa en `en_US-kristin-medium` (dominio público, 11,5 horas de audiolibros LibriVox, entrenado desde cero durante 2.000 épocas).

La innovación principal no está en la arquitectura sino en el pipeline de fonemización: se elimina eSpeak-NG por completo (0 binarios y 0 datos GPLv3) y se sustituye por dos lexicones limpios. El vietnamita usa un G2P determinista propio (`g2pVietnameseSyllableIpa`) con 6.873 sílabas; el inglés usa CMUdict (BSD-2-Clause) mapeado de ARPAbet a IPA con 124.917 entradas. El campo `"phoneme_type": "espeak"` que permanece en los `.onnx.json` es solo una etiqueta de esquema Piper que identifica el mapa símbolo IPA a ID; la búsqueda en tiempo de ejecución se hace con Kotlin/Swift puro sobre los lexicones limpios.

## Capacidades

- Síntesis de voz neuronal offline en vietnamita e inglés a 22,05 kHz.
- Tres timbres diferenciados: femenino vietnamita del norte (`Linh`), masculino grave vietnamita (`Minh`) y femenino literario en inglés estadounidense (`Clara`).
- Fonemización sin eSpeak-NG mediante lexicones IPA propios (6.873 sílabas vietnamitas y 124.917 entradas inglesas).
- Inferencia 100 % en dispositivo con ONNX Runtime en Android e iOS.
- Cuantización INT8 para reducir huella de memoria y almacenamiento.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.

## Casos de uso

- Narración de libros en la aplicación Riffle: el paquete está diseñado específicamente para leer libros en voz alta en Android e iOS con las voces `Linh`, `Minh` y `Clara`, aprovechando la inferencia offline y la ausencia de dependencias GPL.
- Audiolibros privados en dispositivos móviles: al ejecutarse 100 % en el dispositivo con 3 GB de RAM mínimos, permite convertir texto en audio sin enviar contenido a servidores, adecuado para usuarios con requisitos de privacidad.
- Aplicaciones comerciales en tiendas de aplicaciones: el paquete multicomponente con licencias permisivas (CC BY 4.0, FPT Public License, BSD-2-Clause, MIT y dominio público) evita el riesgo legal de distribuir binarios GPLv3 como eSpeak-NG en Google Play o App Store.
- Lectura accesible para personas con discapacidad visual: la voz `vi_minh_narrator_v4`, entrenada sobre un clúster de hablante masculino con 59,4 dB de SNR medio, ofrece una locución clara y estable para narración prolongada.
- Aprendizaje de idiomas: la disponibilidad de voces nativas en vietnamita e inglés permite practicar pronunciación y escucha en aplicaciones educativas sin conexión.
- Prototipado de asistentes de voz embebidos: los modelos ONNX INT8 de ~19 MB se integran en dispositivos con recursos limitados mediante ONNX Runtime, sin necesidad de GPU dedicada.
- Generación de contenido en lote para editoriales: la licencia permisiva permite sintetizar grandes volúmenes de texto en vietnamita e inglés para catálogos de audiolibros comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM mínima: 3 GB (Android e iOS, según la model card).
- VRAM estimada para inferencia: no disponible; el modelo está pensado para CPU móvil con ONNX Runtime y cada voz INT8 ocupa entre 18,6 y 19,3 MB.
- GPU recomendadas: no disponible; no se especifican GPU de escritorio ni aceleradores.
- Cabe en GPU de consumo: no disponible como dato explícito, aunque el tamaño INT8 (~19 MB) sugiere que cabría en cualquier GPU moderna; no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime en Android e iOS; Piper (MIT) como esquema de configuración; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño / cuantización | Licencia | Contexto / notas |
|---|---|---|---|---|---|
| Riffle Voice v4 | Piper VITS (ONNX INT8) | vi, en | ~18,6-19,3 MB por voz | Paquete permisivo (CC BY 4.0, FPT, BSD-2, MIT, PD) | Sin eSpeak-NG; offline móvil |
| Piper `vi_VN-vais1000-medium` | Piper VITS | vi | Checkpoint base del que deriva Linh/Minh | CC BY 4.0 + MIT | Requiere eSpeak-NG para fonemización |
| Piper `en_US-kristin-medium` | Piper VITS | en | Base de Clara (dominio público) | Dominio público + MIT | 11,5 h LibriVox; entrenado 2.000 épocas |
| eSpeak-NG | TTS basado en reglas | multilingüe | Binarios y datos | GPLv3 | No permitido en apps comerciales cerradas |

La ventaja diferencial de Riffle Voice v4 frente a Piper estándar es la eliminación de eSpeak-NG y la inclusión de lexicones fonéticos propios con licencias permisivas, lo que facilita su distribución comercial en móvil. No se dispone de datos de benchmarks comparativos de calidad de voz (MOS u otros) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; las voces derivan de corpus concretos (VAIS-1000, FOSD Male, LibriVox) que pueden reflejar sesgos de acento, género y registro de esas fuentes.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero un TTS puede producir prosodia incorrecta o pronunciaciones erróneas ante palabras fuera de los lexicones (6.873 sílabas vietnamitas y 124.917 entradas inglesas).
- Limitaciones de idioma: solo vietnamita e inglés; no hay soporte para otros idiomas.
- Restricciones de licencia: la licencia es un paquete multicomponente; es obligatorio conservar las atribuciones de CC BY 4.0 (VAIS-1000) y cumplir la FPT Public License para `vi_minh_narrator_v4`. El uso comercial está permitido siempre que se respeten las atribuciones y se indiquen las modificaciones.
- Dependencia de CMUdict para inglés: la cobertura se limita a las 124.917 entradas del diccionario; palabras nuevas o nombres propios pueden requerir manejo adicional.
- Requisito de 3 GB de RAM: puede ser limitante en dispositivos móviles de gama baja.
- Distribución: las voces se descargan bajo demanda dentro de la compra única Collector's Edition de Riffle; no se descargan por defecto.
- El campo `"phoneme_type": "espeak"` en los `.onnx.json` es solo una etiqueta de esquema Piper; no implica uso de eSpeak-NG en tiempo de ejecución, pero puede confundir a integradores que inspeccionen la configuración.
- No se han publicado métricas objetivas de calidad (MOS, WER de reconocimiento) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dukedinh-io/riffle-voice-v4
- Politica de privacidad de Riffle: https://riffle-reader-prod.web.app/privacy
- Terminos de servicio de Riffle: https://riffle-reader-prod.web.app/terms
- VAIS-1000 (IEEE DataPort, DOI 10.21227/H2B887): https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus
- FOSD Male Speech Dataset (DOI 10.17632/3zz6txz35t.7): https://doi.org/10.17632/3zz6txz35t.7
- Piper (Rhasspy): https://github.com/rhasspy/piper
- Piper voices: https://huggingface.co/rhasspy/piper-voices
- Piper checkpoints: https://huggingface.co/rhasspy/piper-checkpoints
- Paper de referencia VITS (arXiv:2104.01497): https://arxiv.org/abs/2104.01497
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Contacto de soporte: ducdinh08239@gmail.com
