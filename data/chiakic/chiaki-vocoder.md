# chiakic/chiaki-vocoder

## Resumen

Chiaki-Vocoder es un vocoder neuronal de tipo NSF-HiFiGAN desarrollado por Chiaki.C (usuario chiakic) que convierte mel-espectrogramas y curvas de f0 en forma de onda de audio. Está disenado especificamente para sintesis de voz cantada y se integra con los ecosistemas DiffSinger y OpenUtau, utilizando la misma interfaz y configuracion de mel que los vocoders comunitarios de OpenVPI a 44,1 kHz y 128 bins. El modelo se ha entrenado desde cero, sin pesos preentrenados, con aproximadamente 22 horas de audio.

La relevancia del proyecto radica en su licencia: mientras buena parte de los vocoders compartidos en la comunidad de sintesis de canto tienen licencias solo para uso no comercial, Chiaki-Vocoder se publica bajo Apache 2.0, lo que permite uso comercial, ajuste fino y redistribucion manteniendo la licencia y el archivo NOTICE.txt. El generador cuenta con 14,2 millones de parametros y se distribuye principalmente en formato ONNX para inferencia.

La version actual, 2026.11.1, es un ajuste fino de la 2026.11 orientado a mejorar las notas graves. El autor advierte que la mayor parte de los datos de entrenamiento son grabaciones de su propia voz femenina, por lo que otras voces, especialmente masculinas o muy distintas, pueden sonar peor. El modelo esta pensado para voz cantada; el habla no ha sido probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NSF-HiFiGAN (generador HiFiGAN con fuente NSF de 8 armonicos) |
| Parametros totales | 14,2 M (generador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada mel [1, T, 128] y f0 [1, T]; salida [1, T x 512]) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX en float32) |
| Idiomas soportados | no disponible (independiente del idioma; depende del modelo acustico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inferencia), ckpt (pesos del generador), ckpt con generador y discriminadores para ajuste fino |

Configuracion de mel: 44,1 kHz, hop 512, ventana y FFT 2048, 128 bins, rango 40-16000 Hz, escala slaney, magnitud en logaritmo natural. El modelo acustico debe usar exactamente la misma configuracion de mel.

## Arquitectura y entrenamiento

El modelo es un vocoder NSF-HiFiGAN: un generador HiFiGAN con fuente NSF completa de 8 armonicos que recibe mel-espectrogramas y una curva de f0 en Hz y produce la forma de onda. Los discriminadores empleados durante el entrenamiento son MPD, MSD, MRD y MS-SB-CQTD; este ultimo, un discriminador multi-escala de subbanda CQT, se adapto de Amphion (MIT). El codigo de entrenamiento es openvpi/SingingVocoders (MIT, commit a930663) sin pesos preentrenados.

Los datos de entrenamiento suman aproximadamente 22 horas de audio: unas 11 horas de grabaciones propias del creador de la voicebank, VocalSet, NIT SONG070 y mels renderizados por lotes con el modelo acustico. El computo empleado fue de unas 230 horas de GPU en la nube (209 h en AWS A10G y unas 20 h en Colab L4) mas una maquina local Apple Silicon, incluyendo experimentos fallidos y multiples rondas de pruebas de escucha a ciegas. No se menciona uso de RLHF ni DPO; las decisiones de publicacion se tomaron mediante A/B a ciegas, y metricas objetivas como SingMOS, error de mel, HNR, rugosidad y nitidez no lograron ordenar candidatos cercanos.

## Capacidades

- Conversion de mel-espectrograma y f0 a forma de onda de audio a 44,1 kHz.
- Sintesis de voz cantada integrada con DiffSinger y OpenUtau (unico uso probado).
- Compatibilidad con cualquier pipeline que genere mels con la configuracion OpenVPI de 44,1 kHz y 128 bins y una curva de f0.
- Soporte de tone shift (SHFC) en OpenUtau, aunque con menor naturalidad que pc_nsf_hifigan; se recomienda no bajar de -7 semitonos.
- Ajuste fino disponible mediante el checkpoint con generador y discriminadores y la configuracion de entrenamiento de la etapa final.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es un componente de sintesis, no un modelo de lenguaje.

## Casos de uso

- Produccion de voicebanks para OpenUtau: el vocoder se puede empaquetar en la carpeta dsvocoder/ de una voicebank o instalarse como dependencia .oudep, lo que permite a los creadores distribuir una voicebank completa con licencia Apache 2.0.
- Sintesis de canciones con DiffSinger: al aceptar la salida mel y f0 de los modelos acusticos DiffSinger, se integra en el flujo habitual de renderizado de canciones sin cambios en la configuracion de mel.
- Proyectos comerciales de sintesis de canto: la licencia Apache 2.0 permite usar el vocoder en productos comerciales, algo que muchos vocoders comunitarios no permiten.
- Investigacion en vocoders: al incluir codigo de entrenamiento reproducible, checkpoints de ajuste fino y NOTES.md con la receta, sirve como base para experimentos con nuevos datasets o arquitecturas de discriminadores.
- Ajuste fino con voces propias: el checkpoint finetune/ permite reentrenar el generador con grabaciones adicionales mediante SingingVocoders (parametro finetune_ckpt_path), lo que resulta util para adaptar el timbre a voces masculinas o distintas.
- Creacion de herramientas de conversion de voz cantada: cualquier sistema que produzca mels con la configuracion OpenVPI y f0 puede usar el vocoder como etapa final de sintesis.
- Evaluacion comparativa de vocoders: su naturaleza abierta y sus pesos ONNX facilitan incluirlo como referencia en estudios de calidad de sintesis cantada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos estandar en la informacion disponible. El autor aporta resultados de pruebas de escucha a ciegas:

| Comparacion | Resultado |
|---|---|
| 2026.11.1 vs 2026.11, voz masculina grave (baritono DiffSinger) | 2026.11.1: 3, 2026.11: 0, iguales: 1 |
| 2026.11.1 vs 2026.11, canciones DiffSinger (4 voicebanks) | 3 / 3 / 2, aproximadamente igual |
| 2026.11.1 vs 2026.11, tone shift -7, -4 y +7 semitonos | 3 / 2 / 1, aproximadamente igual |
| 2026.11 vs OpenVPI pc_nsf_hifigan 2025.02, lineas suaves (3 voicebanks) | 2 / 2 |
| 2026.11 vs pc_nsf, lineas agudas | 2 / 2 |
| 2026.11 vs pc_nsf, lineas de estribillo | chiaki: 4, pc_nsf: 2, iguales: 2 |
| 2026.11 vs pc_nsf, cancion completa exportada de OpenUtau | chiaki: 8, pc_nsf: 3, iguales: 1 (en lineas agudas 4/0) |
| 2026.11 vs pc_nsf, tone shift a -4, -7 y +7 semitonos | chiaki: 1, pc_nsf: 11 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 14,2 M de parametros el generador es muy ligero (decenas de MB en float32), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en AWS A10G (24 GB) y Colab L4, pero para inferencia no se requiere esa capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer y probablemente en CPU para longitudes moderadas, aunque no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime a traves de OpenUtau/DiffSinger; los checkpoints ckpt requieren el codigo de SingingVocoders para cargar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chiaki-Vocoder 2026.11.1 | 14,2 M | mel 128 bins + f0, 44,1 kHz | Mejor en estribillos y lineas agudas que pc_nsf en pruebas del autor; peor en tone shift | Apache 2.0 | Hugging Face, ONNX y ckpt |
| OpenVPI pc_nsf_hifigan 2025.02 | no disponible | mel 128 bins + f0, 44,1 kHz | Mejor en tone shift (11 a 1) y respiraciones; referencia de la comunidad | no disponible en la informacion | no disponible en la informacion |
| Vocoders comunitarios no comerciales | no disponible | mel 128 bins + f0 | no disponible | solo uso no comercial en muchos casos | no disponible |

## Limitaciones y advertencias

- Sesgo de timbre: la mayor parte de los datos son grabaciones de una voz femenina; voces masculinas o muy distintas pueden sonar peor. Las voces masculinas graves (por debajo de aproximadamente C3) eran mas asperas que con pc_nsf en 2026.11, aunque 2026.11.1 lo mejora.
- El habla no ha sido probada; el modelo esta entrenado principalmente con canto.
- El tone shift (SHFC) suena menos natural que con pc_nsf_hifigan porque se entreno sin pc_aug; se recomienda mantenerlo por encima de -7 semitonos y no usar curva de pitch de vocoder.
- Algunas respiraciones e inspiraciones suenan menos naturales que con pc_nsf.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede generar artefactos en mels o f0 fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, ajuste fino y redistribucion siempre que se conserven la licencia y NOTICE.txt; se sugiere el credito "Chiaki-Vocoder by Chiaki.C, Apache-2.0".
- Solo se ha probado con DiffSinger y OpenUtau; otros usos no estan verificados.
- El modelo acustico debe usar exactamente la misma configuracion de mel (44,1 kHz, hop 512, FFT 2048, 128 bins, 40-16000 Hz, slaney); de lo contrario la salida sera incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-vocoder
- Releases (incluye el .oudep): https://github.com/chiakich/chiaki-vocoder/releases/latest
- NOTES.md (receta de entrenamiento y evaluacion): https://huggingface.co/chiakic/chiaki-vocoder/blob/main/NOTES.md
- Codigo de entrenamiento SingingVocoders: https://github.com/openvpi/SingingVocoders
- Amphion (discriminador MS-SB-CQTD): https://github.com/open-mmlab/Amphion
- Ko-fi del autor: https://ko-fi.com/chiakic
- OpenUtau: https://github.com/stakira/OpenUtau
- DiffSinger: https://github.com/openvpi/DiffSinger
