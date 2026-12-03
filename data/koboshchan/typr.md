# koboshchan/typr

## Resumen

Typr (RevTypr v4.4) es un paquete de modelos neuronales desarrollado por koboshchan que genera procesos de escritura humana: no texto final, sino la secuencia completa de pulsaciones, pausas, borrados, selecciones y movimientos de cursor que un humano realiza al redactar un texto. El sistema se compone de seis submodelos (un VAE de persona de escritor, una red de punteros de revisión, un adaptador LoRA sobre MiniCPM5-1B, una red de motor de tecleo, una red de pausas y un discriminador conductual) que trabajan en cadena para producir trayectorias de escritura realistas.

El modelo se entrena exclusivamente con trayectorias reales del corpus KLiCKe (koboshchan/klicke-events), sin datos sintéticos, y garantiza por construcción matemática una tasa de replay exacto del 100 %: dado un texto final, el sistema puede reproducir carácter a carácter el proceso que lo generó. Está construido sobre el modelo base openbmb/MiniCPM5-1B mediante un adaptador LoRA de rango 16, y el repositorio completo ocupa unos 100 MB.

Su relevancia actual radica en aplicaciones de autenticación conductual, detección de escritura generada por IA, simulación de usuarios para pruebas de editores de texto y estudios de procesos cognitivos de escritura. La licencia MIT y el reducido tamaño del bundle facilitan su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 6 submodelos: WriterPersonaVAE (VAE de 16 dimensiones), RevPointerNet (Char-U-Net de 2 escalas + Patch Transformer stride-8), OldTextLLM (LoRA r=16 sobre openbmb/MiniCPM5-1B), TypoMotorNet (Pointer-Generator a nivel de carácter con KV-cache), PauseNet (ConvNeXt dilatado multiescala) y HumanDiscriminator |
| Parametros totales | No disponible (bundle de ~100 MB; RevPointerNet 5,26 M, PauseNet 2,65 M, VAE 398 KB, LoRA 43 MB, motor 26 MB, discriminador 292 KB; el modelo base MiniCPM5-1B se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) y .pt (PyTorch) para los submodelos |

## Arquitectura y entrenamiento

Typr no es un transformer monolítico, sino un pipeline modular de seis componentes. WriterPersonaVAE codifica el estilo del escritor en un espacio latente de 16 dimensiones con un banco empírico de escritores reales. RevPointerNet, una Char-U-Net de dos escalas combinada con un Patch Transformer de stride 8, modela las decisiones de revisión. OldTextLLM es un adaptador LoRA de rango 16 sobre openbmb/MiniCPM5-1B que genera el texto previo a la revisión. TypoMotorNet implementa un Pointer-Generator a nivel de carácter con caché KV para el motor de tecleo. PauseNet, una ConvNeXt dilatada multiescala de 2,65 M de parámetros, modela las pausas. Finalmente, HumanDiscriminator es un discriminador conductual calibrado que sirve para el reranking con `--best-of`.

El entrenamiento se realizó exclusivamente sobre trayectorias humanas reales del dataset koboshchan/klicke-events (4.346 ensayos de entrenamiento, 243 de validación y 240 de test, con aislamiento estricto de escritores), derivado del corpus KLiCKe de Tian, Crossley y Van Waes (2025), sin ningún dato sintético. La innovación principal es la garantía de replay exacto por construcción matemática: la salida del sistema reconstruye carácter a carácter el texto final. El ajuste se realizó mediante GRPO iterativo en cuatro rondas, con guardas anti-gibberish y centrado en la distribución de borrados macro en la ronda final.

## Capacidades

- Generación de procesos de escritura humana completos: secuencias de pulsaciones, pausas, borrados, selecciones y movimientos de cursor.
- Replay exacto carácter a carácter del texto final (100 % en el conjunto de test retenido).
- Modelado de pausas intra-palabra, entre palabras y a nivel de documento mediante PauseNet.
- Simulación de estilos de escritor individuales mediante el VAE de persona de 16 dimensiones.
- Generación de revisiones y borrados realistas (borrados macro, selecciones, saltos de cursor).
- Reranking de candidatos mediante un discriminador conductual calibrado (`--best-of`).
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidades multilingües: no disponibles (entrenado sobre corpus KLiCKe, presumiblemente en inglés, aunque no se especifica).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Autenticación conductual de escritores: el VAE de persona y las 30 características de tecleo permiten construir perfiles biométricos de escritura y verificar la identidad de un usuario comparando su trayectoria real con la distribución modelada.
- Detección de escritura generada por IA: el discriminador conductual y las métricas de alineación (AUC de proceso Turing de 0,6765) permiten distinguir trayectorias humanas de las sintéticas, útil en entornos educativos y de integridad académica.
- Simulación de usuarios para pruebas de editores de texto: el pipeline genera trayectorias realistas con pausas, borrados y navegación de cursor, lo que permite probar la UX de editores, correctores y herramientas colaborativas con carga sintética conductualmente plausible.
- Investigación en procesos cognitivos de escritura: los submodelos permiten estudiar cómo varían las pausas y revisiones según el estilo del escritor y el tipo de texto, generando datos controlados para experimentos de psicolingüística.
- Generación de datos sintéticos para entrenar detectores: el sistema produce trayectorias etiquetadas como sintéticas que sirven para aumentar el conjunto de entrenamiento de clasificadores de autenticidad.
- Reproducción forense de documentos: dado un texto final, el replay exacto permite reconstruir una trayectoria de escritura plausible para análisis de autoría o docencia.
- Pruebas de regresión en aplicaciones de escritura colaborativa: la simulación de múltiples personas permite generar escenarios de edición concurrente realistas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 64 ensayos de test retenidos de koboshchan/klicke-events (pure-raw, best-of-1, sin postedición):

| Métrica | Valor | Nota |
|---|---|---|
| Exact Replay Rate | 1,0 (100 %) | 64/64, replay exacto carácter a carácter |
| 5-Fold Process Turing AUC | 0,6765 | Ideal 0,50 (indistinguible de humano) |
| Calibrated Discriminator Human Score | 0,7917 | Puntuación del discriminador calibrado |

Alineación conductual frente a humanos reales (KLiCKe):

| Característica | Humanos | Typr v4.4 | Wasserstein 1D |
|---|---:|---:|---:|
| Pausa intra-palabra (`pause_ctx_mid_word`) | 0,462 | 0,464 | 0,017 |
| Proporción de revisión intra-documento | 0,365 | 0,346 | 0,058 |
| Longitud media de ráfaga (caracteres) | 9,00 | 9,44 | 0,620 |
| Longitud media de borrado (caracteres) | 3,82 | 3,17 | 0,805 |
| Log-tiempo de espera total | 10,44 | 10,29 | 0,160 |
| Pausas por 100 caracteres | 20,19 | 17,24 | 3,111 |
| Saltos de cursor por 1k caracteres | 16,04 | 13,06 | 4,394 |

Progresión del GRPO iterativo (pure-raw, 64 ensayos de test):

| Etapa | Exact Replay | Turing AUC | `del_len_mean` | `del_len_p90` |
|---|---:|---:|---:|---:|
| Ronda 2 + OldTextLLM | 100,0 % | 0,8188 | 2,42 | 4,88 |
| Ronda 3 (GRPO + anti-gibberish) | 100,0 % | 0,8125 | 2,85 | 5,33 |
| Ronda 4 (macro deletion center) | 100,0 % | 0,6765 | 3,17 | 6,39 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el bundle completo ocupa ~100 MB, pero requiere descargar el modelo base openbmb/MiniCPM5-1B (1B parámetros), que en fp16 ocupa aproximadamente 2 GB y en cuantización de 4 bits en torno a 0,7 GB.
- El resto de submodelos (RevPointerNet, PauseNet, TypoMotorNet, VAE, discriminador) son de tamaño reducido (entre 292 KB y 26 MB) y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el pipeline completo en fp16; una RTX 3060 o superior es suficiente. Para el modelo base en precisión completa se recomienda RTX 4090, A100 o H100 si se busca throughput alto.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas (RTX 3060, 4060, 4090, etc.).
- Opciones de despliegue: el repositorio incluye código propio (github.com/koboshchan/typr) y una aplicación web; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El adaptador LoRA es compatible con el ecosistema Hugging Face PEFT sobre MiniCPM5-1B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la categoría de generación de procesos de escritura humana. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Typr (RevTypr v4.4) | Bundle ~100 MB + base 1B | No disponible | MIT | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre el corpus KLiCKe, por lo que su generalización a otros idiomas, géneros o poblaciones de escritores no está validada.
- El AUC de proceso Turing de 0,6765 indica que un discriminador todavía puede distinguir las trayectorias generadas de las humanas con cierta fiabilidad; no es indistinguible de un humano real.
- Varias características conductuales presentan desviaciones notables: pausas por 100 caracteres (17,24 frente a 20,19 humanos), saltos de cursor (13,06 frente a 16,04) y caracteres borrados por 100 caracteres (13,32 frente a 23,97).
- El replay exacto del 100 % está garantizado por construcción, pero no implica que la trayectoria generada sea la que realmente produjo el texto original.
- Riesgo de alucinación en el componente OldTextLLM (MiniCPM5-1B) al generar texto previo a la revisión; el autor menciona una guarda anti-gibberish en la ronda 3 del GRPO.
- Licencia MIT: permite uso comercial, pero el modelo base MiniCPM5-1B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos demográficos ni de estilo; el aislamiento estricto de escritores en el split reduce la fuga de datos, pero no elimina posibles sesgos del corpus.
- El repositorio tiene muy poca tracción (59 descargas, 0 likes) y los benchmarks no están verificados de forma independiente (`verified: false`).
- No hay información sobre el pipeline de inferencia estándar (pipeline tag no disponible), lo que puede complicar la integración con herramientas convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koboshchan/typr
- Código fuente, pipeline de entrenamiento y aplicación web: https://github.com/koboshchan/typr
- Dataset de entrenamiento: https://huggingface.co/datasets/koboshchan/klicke-events
- Licencia: https://github.com/koboshchan/typr/blob/main/LICENSE
- Corpus KLiCKe original: https://github.com/terryyutian/KLiCKe-Corpus
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Logo: https://huggingface.co/koboshchan/typr/resolve/main/logo.svg
