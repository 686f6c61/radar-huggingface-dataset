# ekremcet/nano-conformer-tr

## Resumen

Nano Conformer TR v6 es un sistema de reconocimiento automático del habla (ASR) en turco desarrollado por ekremcet, disenado para funcionar en CPU y dispositivos de borde (edge) con un consumo de recursos muy reducido. Combina un encoder Conformer-CTC de 20 capas con tecnicas de squeeze temporal y RoPE (65,16 M de parametros), una cabeza de contexto de etiquetas con atencion acustica local, una tabla de contexto de palabras PMI en turco y un rescorer neuronal de dos pasadas (14,40 M de parametros) que puntua los candidatos N-best en paralelo.

El modelo se ha entrenado desde cero con destilacion acustica en linea sin sobrecoste computacional, usando Whisper-Large-v3-Turbo como profesor, sobre corpus publicos y sinteticos en turco. Su relevancia actual radica en que ofrece un WER del 12,94 % en FLEURS-TR y del 21,60 % en telefonia ruidosa de 8 kHz a 6 dB, con 0 % de alucinacion en silencio, todo ello en formato ONNX QInt8 de 70,26 MB para el encoder y 16,27 MB para el rescorer, lo que lo hace viable en CPU sin GPU.

La arquitectura esta pensada para el turco, un idioma aglutinante con morfologia compleja, mediante una tokenizacion BPE de 512 tokens con digitos atomicos y mecanismos especificos de modelado de fronteras de palabra y morfologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC de 20 capas con Squeeze-RoPE, U-Net temporal, Self-Conditioned InterCTC y rescorer Transformer de 6 capas con cross-attention |
| Parametros totales | 65,16 M (encoder) + 14,40 M (rescorer) + 380,9 K (cabeza de contexto) + 98,3 K (atencion local) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de atencion local de ±160 ms y 512 tokens BPE) |
| Tipos de cuantizacion | QInt8 por canal (ONNX), FP16 (cabeza de contexto), FP32 (ONNX completo) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_quantized.onnx, model.onnx), NPZ (head_v6_eco.npz), PKL.GZ (tr_4gram_lm.pkl.gz) |

## Arquitectura y entrenamiento

El encoder es un Conformer-CTC de 20 capas con Self-Conditioned InterCTC en las capas 4, 16 y 18, frontend Conv2D de 4 capas sobre espectrogramas Log-Mel de 80 bins con tramas de 40 ms (mantenido en FP32 durante la exportacion QInt8), y un mecanismo de squeeze temporal U-Net con factores (4, 16) que reduce las capas intermedias a 80 ms y las reescala a 40 ms mediante skip connections. La tokenizacion es BPE turco de 512 tokens con digitos atomicos (split_digits=True). El entrenamiento se realizo con Muon + AdamW, EMA y destilacion acustica a nivel de trama en linea: se alimenta al estudiante audio ruidoso (telefonia G.711 de 8 kHz con ruido de fondo) mientras se alinean las tramas internas con las capas 16 y 32 de Whisper-Large-v3-Turbo limpio. Las cabezas de destilacion se descartan en la exportacion para no anadir coste en inferencia.

La cabeza de contexto de etiquetas (Logit-Residual Label-Context CTC Head) condiciona los logits CTC sobre las tramas del encoder en offsets (-4, -2, -1, 0, +1, +2, +4), es decir, ±160 ms, mas los ultimos k=2 subwords emitidos, para modelar la morfologia aglutinante turca en una sola pasada. Se complementa con una atencion acustica local dilatada de 7 taps (98,3 K parametros) y una tabla de contexto de palabras PMI de 4-gramas en turco (9,31 MB) que puntua fronteras de palabra durante la busqueda por prefijos sin sesgo de eliminacion de palabras. El rescorer de dos pasadas es un decoder Transformer causal con cross-attention de 6 capas Pre-LN (d=384, 8 cabezas, ffn=1536) que atiende a las tramas congeladas del encoder y puntua los 16 candidatos del beam de la primera pasada en una unica pasada paralela con teacher forcing (w_p1=1,0, w_aed=0,30, w_len=0,20), reduciendo sustituciones sin alucinacion autoregresiva.

## Capacidades

- Reconocimiento automatico del habla en turco con CTC y decodificacion greedy, beam-16 y rescoring de dos pasadas.
- Manejo especifico de morfologia aglutinante turca mediante cabeza de contexto de etiquetas y atencion local.
- Reconocimiento robusto de entidades y digitos hablados (100 % de coincidencia exacta en digitos en el conjunto de 551 muestras).
- Tolerancia a ruido de telefonia G.711 de 8 kHz a 6 dB de SNR.
- Cero alucinacion en silencio (0 % en 100 muestras de silencio).
- Ejecucion en CPU con ONNX Runtime y cuantizacion QInt8 por canal sin perdida de precision frente a BF16 en GPU.
- No dispone de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento; es un modelo puramente ASR.

## Casos de uso

- Atencion al cliente telefonica: el modelo transcribe audio de telefonia G.711 de 8 kHz con ruido de fondo (21,60 % WER a 6 dB) en CPU, lo que permite desplegar transcripcion en centralitas VoIP sin GPU y con latencia de decenas de milisegundos por clip.
- Verificacion de identidad por voz en call centers: reconoce digitos y numeros de identificacion con 100 % de coincidencia exacta en el conjunto de entidades y digitos hablados, adecuado para confirmar codigos de verificacion o numeros de documento.
- Subtitulado y transcripcion de contenido en turco: con 12,94 % WER en FLEURS-TR y 3,42 % CER, sirve para generar subtitulos o actas de reuniones en entornos sin GPU dedicada.
- Asistentes de voz en dispositivos de borde: el encoder QInt8 de 70,26 MB y el rescorer de 16,27 MB caben en memoria de dispositivos embebidos y se ejecutan con ONNX Runtime en CPU con ~28 ms por clip en modo greedy.
- Transcripcion offline en aplicaciones moviles o de escritorio: el formato ONNX y la ausencia de dependencia de GPU permiten integrar el modelo en aplicaciones locales para dictado o notas de voz.
- Procesamiento de audio de baja calidad en archivos historicos: la destilacion con audio ruidoso de 8 kHz y la tabla PMI de 4-gramas ayudan a transcribir grabaciones telefonicas o de radio con ruido.
- Pipeline de analisis de llamadas para cumplimiento normativo: la transcripcion en CPU con 0 % de alucinacion en silencio reduce el riesgo de texto inventado en segmentos sin habla, importante en auditoria.

## Benchmarks y rendimiento

| Modelo / modo de decodificacion | FLEURS-TR test (715) WER / CER | Telefonia ruidosa 8 kHz G.711 6 dB (715) WER / CER | Entidades y digitos hablados (551) WER / CER | Coincidencia exacta de digitos | Alucinacion en silencio (100) | Latencia CPU (enc + rescore) |
|---|---:|---:|---:|---:|---:|---:|
| Nano Conformer TR v3 (9,8 M, 11,7 MB INT8) | 26,90 % / — | — | 6,10 % / — | 97,6 % | 0 % | ~14 ms |
| Nano Conformer TR v5 (38,0 M + 10,0 M, 54,0 MB INT8, 2-Pass) | 17,57 % / 4,58 % | 29,89 % / 10,21 % | 2,16 % / 0,66 % | 100,0 % | 0 % | 23,5 + 27,5 ms |
| v6 Stage 1 Plain CTC Greedy (sin cabeza / sin LM) | 15,64 % / 3,88 % | 25,26 % / 7,63 % | 2,04 % / 0,43 % | 100,0 % | 0 % | ~26 ms |
| v6 Single-Pass Greedy (71,3 MB CPU QInt8) | 14,14 % / 3,62 % | 23,22 % / 7,46 % | 5,29 % / 2,06 % | 99,7 % | 0 % | 28,2 ms |
| v6 Pass-1 Beam-16 (71,3 MB CPU QInt8) | 13,51 % / 3,60 % | 22,02 % / 7,28 % | 3,10 % / 0,91 % | 99,7 % | 0 % | 28,2 ms + beam |
| v6 2-Pass Rescore (87,6 MB CPU QInt8, por defecto) | 12,94 % / 3,42 % | 21,60 % / 7,08 % | 2,99 % / 0,94 % | 100,0 % (551/551) | 0 % | 28,2 + 39,7 ms |

La cuantizacion QInt8 por canal en ONNX iguala o mejora a BF16 en GPU en todos los conjuntos: 12,94 % frente a 13,01 % en FLEURS, 21,60 % frente a 21,70 % en telefonia ruidosa a 6 dB, 2,99 % frente a 3,18 % en entidades habladas y 100,0 % en digitos exactos, con 0,0 % de alucinacion en silencio.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el encoder QInt8 ocupa 70,26 MB, el rescorer 16,27 MB y la cabeza de contexto 1,07 MB, mas la tabla PMI de 9,31 MB (total ~97 MB en disco). La version FP32 del encoder ocupa 251 MB.
- GPU recomendadas: no aplica para el modo CPU ONNX; la model card menciona comparaciones con BF16 en GPU pero no especifica modelos de GPU concretos.
- Cabe en cualquier CPU moderna; no necesita GPU de consumo.
- Opciones de despliegue: ONNX Runtime en CPU (script transcribe_onnx.py con modos rescore, beam y greedy), demo en navegador via Hugging Face Space con ONNX, y demo web en ekrcet.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR ONNX).
- Latencia y throughput estimados: ~28,2 ms por clip en modo greedy en CPU; 28,2 ms + 39,7 ms en modo rescore de dos pasadas; ~26 ms en CTC greedy simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS-TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano Conformer TR v6 | 65,16 M + 14,40 M | No disponible | 12,94 % (2-Pass Rescore) | Apache 2.0 | Hugging Face, ONNX CPU |
| Nano Conformer TR v5 | 38,0 M + 10,0 M | No disponible | 17,57 % | Apache 2.0 | Hugging Face, ONNX CPU |
| Nano Conformer TR v3 | 9,8 M | No disponible | 26,90 % | Apache 2.0 | Hugging Face, ONNX CPU |
| Whisper-Large-v3-Turbo | No disponible (usado como profesor) | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a versiones anteriores del mismo modelo y al profesor empleado en la destilacion, ya que la informacion proporcionada no incluye resultados de otros sistemas ASR turcos comparables.

## Limitaciones y advertencias

- Solo soporta turco; no hay capacidades multilingues.
- La longitud de contexto no esta especificada; la atencion local cubre ±160 ms y la tokenizacion usa 512 tokens BPE, lo que puede limitar la coherencia en clips muy largos si no se segmentan.
- El WER en telefonia ruidosa a 6 dB es del 21,60 %, sensiblemente peor que en audio limpio (12,94 %); en entornos con SNR inferior o codecs distintos el rendimiento puede degradarse.
- Aunque la alucinacion en silencio es del 0 % en las 100 muestras evaluadas, no se garantiza en todos los dominios o condiciones acusticas.
- El modo de dos pasadas anade ~39,7 ms de latencia por clip; en aplicaciones de tiempo real estricto puede ser preferible el modo greedy (~28 ms) a costa de ~1,2 puntos de WER.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se entrena con datos publicos y sinteticos cuyo origen y condiciones no se detallan en la informacion disponible; conviene verificar la procedencia de los corpus.
- No se han publicado datos de sesgos demograficos, acento o dialecto; el rendimiento puede variar segun la variedad de turco hablado.
- El rescorer y la cabeza de contexto requieren cargar archivos adicionales (NPZ, PKL.GZ) junto al ONNX; un despliegue que solo use el encoder tendra un WER peor (15,64 % en CTC greedy simple).

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/nano-conformer-tr
- Demo en Hugging Face Space: https://huggingface.co/spaces/ekremcet/nano-conformer-tr-demo
- Demo web: https://ekrcet.com/models/nano-conformer-tr/
- Paper: no disponible
- Repositorio de codigo: no disponible
