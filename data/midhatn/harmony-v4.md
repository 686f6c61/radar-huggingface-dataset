# MidhatN/Harmony-v4

## Resumen

Harmony v4.1.0 es un hub multimodal modular de ejecucion en dispositivo (on-device) publicado por MidhatN en Hugging Face. No es un unico modelo, sino un conjunto empaquetado de modelos base cuantizados y adaptados para inferencia bare-metal sobre DSP Hexagon v81 y ARM64 en SoCs Snapdragon SM8850 (Snapdragon 8 Elite Gen 5), con packs descargables de 1 clic para core, voz e imagen.

El componente principal es Qwen4-35B-A3B cuantizado a 2,02 bpw con FITQ 2.0 (trunk de 9,02 GiB), que se combina con sidecars LM-head, decodificacion especulativa DFlash2, un OCR arabe Uthmani (Nuqta-0.8B), ASR (Cohere Transcribe 2.0), TTS (Supertonic-3) y generacion de imagen (FLUX.2-klein-4B). El objetivo es ejecutar un LLM MoE de 35B con vision, voz y generacion de imagen en telefonos con 8, 12 o 16 GB de RAM.

Es relevante ahora porque rebaja el umbral de memoria de 11,21 GiB (version 4.0.0 a 2,58 bpw) a 9,02 GiB, lo que permite ejecutar el nucleo en dispositivos de 8 GB, algo inedito en modelos MoE de esa escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM MoE (Qwen4-35B-A3B) cuantizado, con sidecars de decodificacion especulativa (DFlash2), OCR, ASR, TTS y generacion de imagen (DiT FLUX.2-klein-4B) |
| Parametros totales | 35B en el modelo base MoE (Qwen/Qwen4-35B-A3B); el resto de componentes van de 0,8B a 4B |
| Parametros activos | A3B (activos del MoE; valor no detallado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 a 2,02 bpw (s_row-180), 2-bit FWHT-128 (LM-head), W4_G64, Q8_G64, uniform_q4_decq8, Q4AC, Q4E2, ET_N/2 |
| Idiomas soportados | Ingles (en), arabe (ar), multilingue |
| Licencia | apache-2.0-and-component-licenses (licencia "other" con NOTICE por componentes; ver enlace) |
| Formato de pesos | .q4rm, .q4d, .q4ep, .q4p, .q4sc (formato propietario Harmony); VAE en BF16 OpenCL-BN32; fuentes TTF/WOFF2 |

## Arquitectura y entrenamiento

Harmony v4.1.0 es un ensamblaje modular que combina varios modelos base: Qwen/Qwen4-35B-A3B (LLM MoE troncal), OceanZ/Qwen4-35B-A3B-DFlash2 (cabecera de decodificacion especulativa), black-forest-labs/FLUX.2-klein-4B (generacion de imagen), Qwen/Qwen3-4B (text encoder para FLUX.2), CohereLabs/cohere-transcribe-2.0 (ASR), Supertone/supertonic-3 (TTS a 44,1 kHz), pipecat-ai/smart-turn-v3 (deteccion de turnos de voz), SalahALHaismawi/Nuqta-Arabic-OCR-0.8B y Manny8777/waraqa-turath-h96 (OCR de arabe clasico y Uthmani) y mispeech/ced-tiny (pack audio-visual). El pipeline declarado es image-text-to-text.

El troncal se cuantiza con FITQ 2.0 a 2,02 bpw (metodo s_row-180), lo que comprime el LLM MoE hasta 9,02 GiB, frente a 11,21 GiB en la version 4.0.0 con 2,58 bpw. Incluye sidecars de LM-head de 2 bits derivados directamente de BF16 sin tocar (SQNR de 9,295 dB), decodificacion especulativa DFlash2 con grupo GU64, un modulo Engram Q4E2 de 9,84 GiB, un prior ACE GSP y una cabecera de vision de 27 capas. El pack de voz incluye un motor "Pure-C11 Audio-Visual Video" (ced_tiny, campp_voxceleb, yunet, lrasd) de 14,39 MiB. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; los pesos provienen de los modelos base citados, no de un entrenamiento desde cero.

## Capacidades

- Generacion de texto bilingue (ingles y arabe) con razonamiento, codigo y matematicas.
- Modo multimodal image-text-to-text: vision de 27 capas integrada en el pack core.
- OCR de arabe, incluido arabe Uthmani (Quran) con verificacion verbatim de alta fidelidad y OCR de arabe clasico (Waraqa Turath).
- Reconstruccion de texto sagrado (Quran Hafs 'an 'Asim Uthmani) con verificacion de fidelidad reportada al 100 % (137/137 palabras) en el test del autor.
- ASR offline en arabe e ingles mediante Cohere Transcribe 2.0 (2B) cuantizado.
- TTS de 44,1 kHz con Supertonic-3 y deteccion de turnos de voz con Smart Turn v3.2.
- Generacion de imagen mediante FLUX.2-klein-4B (DiT) con text encoder Qwen3-4B y VAE BF16.
- Procesamiento de video audio-visual mediante el pack ced_tiny, YuNet y LRASD.
- Soporte de decodificacion especulativa (DFlash2) y tok/s elevados en dispositivo.
- No se indica soporte explicito de tool calling ni de agentes en la informacion proporcionada.

## Casos de uso

- Asistente conversacional bilingue en dispositivo: ejecutar un MoE de 35B en un telefono Android con 8 GB de RAM, sin conexion a la nube, gestionando conversaciones multilingues en ingles y arabe.
- Verificacion y lectura de texto religioso (Quran Uthmani): el pack incluye OCR Uthmani de 908,6 MiB y un test de fidelidad verbatim del 100 %, util para apps de referencia o transcripcion de manuscritos.
- Transcripcion offline de audio: Cohere Transcribe 2.0 cuantizado usa 1,19 GiB y procesa arabe a 11,3 veces tiempo real, valido para dictado o notas de reuniones sin conexion.
- Traduccion y asistencia bilingue es/en en viaje: combinacion de OCR de imagen, ASR y generacion de texto permite traducir carteles y hablar con interlocutores sin cobertura.
- Generacion de imagenes local: el pack FLUX.2-klein-4B de 4,35 GiB permite crear ilustraciones o variaciones en el propio dispositivo, sin coste de API ni dependencia de red.
- Accesibilidad y lectura de documentos: OCR clasico (Waraqa) y Uthmani sobre fotos de libros o manuscritos para leer en voz alta o resumir con el LLM.
- Telefonia y asistencia de voz en vehiculo: el pack de voz de 1,31 GiB con deteccion de turnos y TTS de 44,1 kHz puede integrarse en apps de asistente de conduccion sin conexion.
- Desarrollo de aplicaciones edge AI: los formatos .q4rm y el motor Hexagon v81 permiten empaquetar modelos en apps Android distribuidas por Google Play (Closed Testing mencionado) para casos de uso con privacidad estricta.

## Benchmarks y rendimiento

Resultados reportados por el autor en Snapdragon 8 Elite Gen 5 (SM8850), motor harmony-hexagon-v81 v4.1.0, core de 2,02 bpw s_row-180:

| Metrica / Carga | Resultado | Notas |
|---|---|---|
| Huella del troncal | 9,02 GiB (9.683.927.040 B) | 2,19 GiB menos que v4.0.0 (2,58 bpw, 11,21 GiB) |
| Fidelidad verbatim del Quran | 100 % (137/137 palabras) | Hafs 'an 'Asim Uthmani; sin alucinacion ni token bleed |
| A8 Ship Intelligence Exam | 126 / 150 | Razonamiento, codigo, matematicas y verificacion Quran (EN+AR) |
| Decodificacion de codigo SM8850 16 GB (AL=5,82, 128t) | 27,9 tok/s wall / 39,4 tok/s zero-miss | hc = 394,7 ms, df2 = 382,8 ms, qsa = 350,0 ms |
| Decodificacion de codigo SM8850 8 GB (2800M) | 16,0 tok/s wall / 29,1 tok/s zero-miss | +26,0 % wall y +36,6 % zero-miss por Speed Bombs A-D |
| Decodificacion en arabe SM8850 8 GB (2800M) | 11,0 tok/s wall / 17,3 tok/s zero-miss | 11,0-15,2 tok/s en 8-16 GB; 100 % de salida pura en arabe |
| Prefill con prompt largo (P=2000) | 467,5-519,2 tok/s | 467,5 tok/s en AUTO, hasta 519,2 tok/s con RAM limpia |
| ASR offline en arabe (Cohere 2.0 2B) | RTF 0,0886 (11,3x tiempo real) | 394,95 ms en SM8850 (uniform_q4_decq8) |

No se informa de resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible; solo el A8 Ship Intelligence Exam y las pruebas de rendimiento del autor. El benchmark de FLUX.2-klein-4B esta incompleto en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: el nucleo exige 8 GB de RAM como minimo; el pack core completo ocupa 20,58 GiB en almacenamiento y el troncal cargado 9,02 GiB. El pack de imagen ocupa 4,35 GiB y el de voz 1,31 GiB.
- GPU recomendadas: SoC Qualcomm Snapdragon SM8850 (Snapdragon 8 Elite Gen 5) con Hexagon DSP v81 y CPU ARM64. No se indican GPU de escritorio ni CUDA, ya que el motor es especifico para Hexagon v81 y ARM64.
- Cabe en consumer GPU: no se indica soporte para GPU de consumo tipo RTX o equivalente; el motor esta orientado a telefono. No disponible fuera de Snapdragon/ARM64 segun la informacion proporcionada.
- Despliegue: motor propietario midhatn/harmony-hexagon-v81 v4.1.0 (bare-metal Hexagon DSP + ARM64) y cliente Android midhatn/harmony-android v4.1.0 distribuido por Google Play (Closed Testing) y GitHub Releases. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,9 tok/s wall y 39,4 tok/s zero-miss en codigo en SM8850 de 16 GB; 16,0 tok/s wall en codigo y 11,0 tok/s en arabe en SM8850 de 8 GB; prefill de 467,5-519,2 tok/s; ASR 394,95 ms (RTF 0,0886). El trabajo pesado de cuantizacion, preparacion de artefactos y empaquetado se realizara en maquina de desarrollo; no se especifican requisitos de la maquina de desarrollo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harmony v4.1.0 (Qwen4-35B-A3B, 2,02 bpw) | 35B MoE (A3B) | No disponible | 27,9 tok/s en SM8850 16 GB; 126/150 en examen propio | apache-2.0-and-component-licenses | Hugging Face, motor Hexagon v81, app Android |
| Harmony v4.0.0 (Qwen4-35B-A3B, 2,58 bpw) | 35B MoE (A3B) | No disponible | Troncal de 11,21 GiB; sin datos de tok/s en la informacion | same component licenses (heredadas) | Legado en el mismo repo (v4.0.0-legacy) |
| Harmony v3.0.x (MidhatN/Qwen4-35B-A3B-HexagonV81) | 35B MoE (A3B) | No disponible | No disponible | No disponible | Repositorio separado en HF |
| Qwen/Qwen4-35B-A3B (base sin cuantizar) | 35B MoE (A3B) | No disponible | No disponible | No disponible | HF (modelo base citado) |

No se han localizado en la informacion alternativa equivalente de otro proveedor para edge on-device; la comparativa se limita a las versiones del propio proyecto.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo LLM generativo, aunque el autor reporta 0 % de alucinacion en el test de fidelidad del Quran, no hay garantia general fuera de ese dominio.
- Cuantizacion agresiva: 2,02 bpw puede degradar la calidad frente al modelo base BF16 en tareas complejas; el autor no publica comparativas contra BF16.
- Cobertura de idiomas: solo se declaran ingles, arabe y multilingue generico; no hay evaluacion de otros idiomas.
- Licencia: no es apache-2.0 pura; se define como "apache-2.0-and-component-licenses" con NOTICE por componente. Conviene revisar el NOTICE antes de uso comercial y la licencia de cada modelo base (Qwen, FLUX.2, Cohere, Supertonic, entre otros).
- Hardware restringido: la ejecucion depende de Hexagon v81 y ARM64 (Snapdragon SM8850). No hay soporte publicado para CUDA, x86 ni otras GPU de consumo.
- Almacenamiento: el pack core completo son 20,58 GiB; la instalacion en 8 GB de RAM exige gestionar presupuesto de memoria para los 9,02 GiB del troncal y los add-ons.
- Estado del proyecto: repositorio con 0 descargas y 1 like, creado el 25 de diciembre de 2026; la app Android esta en Closed Testing de Google Play, no en distribucion general.
- El README cita archivos con nombres "legacy" y "bpw225" con etiquetas historicas que pueden confundir; el autor aclara que el LM-head de 2 bits deriva de BF16 sin tocar.
- No hay informacion sobre tool calling, agentes ni context length, por lo que no se recomienda asumir esas capacidades sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/MidhatN/Harmony-v4
- NOTICE de licencias: https://huggingface.co/MidhatN/Harmony-v4/blob/main/NOTICE
- Motor Hexagon v81 v4.1.0: https://github.com/midhatn/harmony-hexagon-v81/releases/tag/v4.1.0
- Cliente Android v4.1.0: https://github.com/midhatn/harmony-android/releases/tag/v4.1.0
- Repositorio legado v3.0.x: https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81
