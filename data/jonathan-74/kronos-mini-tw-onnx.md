# JONATHAN-74/kronos-mini-tw-onnx

## Resumen

Kronos-mini-tw ONNX es una exportación a ONNX del modelo de series temporales financieras NeoQuasar/Kronos-mini, afinado específicamente sobre datos de acciones y ETF taiwaneses (mercados TWSE y TPEX) y empaquetado para inferencia en navegador mediante onnxruntime-web. Lo publica el usuario JONATHAN-74 bajo licencia MIT y está pensado para integrarse en la aplicación tw-stock-analyzer sin necesidad de servidor.

El modelo se apoya en el tokenizador NeoQuasar/Kronos-Tokenizer-2k y trabaja sobre velas japonesas (candlestick) diarias ajustadas por splits y dividendos, con una receta de entrenamiento "leak-free" que evita fuga de información futura al calcular la normalización z-score únicamente sobre la ventana de lookback. Incluye además una corrección de RoPE en la atención cruzada (issue #423 del repositorio shiyu-coder/Kronos) que alinea la consulta de un solo paso con la posición real L-1.

Su relevancia radica en dos factores: por un lado, el tamaño total del artefacto en navegador es de solo 23,05 MB (tokenizador en fp32 y decodificadores S1/S2 en uint8 dinámico), lo que permite ejecutar el modelo íntegramente en el cliente; por otro, la model card publica una auditoría out-of-sample frente a un baseline random-walk que muestra mejoras medibles en precisión direccional a 10 días y en RankIC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de series temporales Kronos (tokenizador + decodificadores S1/S2 con RoPE y atención cruzada); no es un transformer de lenguaje estándar |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; la auditoría usa ventanas de lookback de 40K, 90K y 105K (barras) |
| Tipos de cuantizacion | Tokenizador en fp32; decodificadores S1/S2 en uint8 dinámico |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (con manifiesto de paridad `manifest.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kronos, un pipeline de dos etapas sobre velas japonesas: un tokenizador (NeoQuasar/Kronos-Tokenizer-2k) que discretiza las barras OHLCV en tokens, y dos decodificadores (S1 y S2) que predicen la secuencia futura de tokens. La inferencia es autorregresiva en S1 y con teacher forcing en S2 durante el entrenamiento, con pérdida de entropía cruzada evaluada estrictamente sobre los `pred_len` tokens futuros.

El ajuste fino se realizó sobre un universo de aproximadamente 114 acciones y ETF de TWSE y TPEX con 10 años de barras diarias ajustadas por splits y dividendos, con partición temporal estricta: entrenamiento hasta 2024-12-31, validación hasta 2025-09-30 y test out-of-sample a partir de 2025-09-30. La normalización z-score se calcula solo sobre la ventana de lookback `x[:L]` para evitar fuga de información futura (issue #84/#422 del repositorio shiyu-coder/Kronos). Se incorpora además la corrección de RoPE en atención cruzada (issue #423), que alinea la consulta de un solo paso `s1_sample` con la posición real `L-1` en `decode_s2`.

## Capacidades

- Predicción de series temporales financieras: generación de trayectorias futuras de velas japonesas (OHLCV) a partir de una ventana de lookback.
- Tokenización y decodificación de barras diarias mediante el tokenizador Kronos-2k.
- Inferencia en navegador sin servidor mediante onnxruntime-web.
- Ejecución con cuantización uint8 dinámica en los decodificadores para reducir huella de memoria.
- Soporte de ventanas de lookback variables (la auditoría cubre 40, 90 y 105 barras).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni multilingüismo textual: es un modelo numérico especializado.

## Casos de uso

- Análisis técnico en navegador para acciones taiwanesas: integrar el modelo en tw-stock-analyzer para generar pronósticos de velas diarias a 10 días directamente en el cliente, sin enviar datos a un servidor, aprovechando los 23,05 MB del artefacto ONNX.
- Señales direccionales para carteras de ETF de Taiwán: usar la precisión direccional out-of-sample a 10 días (52,92 % en lookback 40K) como filtro cuantitativo en estrategias de asignación entre ETF TWSE/TPEX.
- Ranking de activos por expectativa de retorno: emplear el RankIC out-of-sample (+0,0639 en lookback 40K) para ordenar un universo de ~114 valores y seleccionar los candidatos con mayor probabilidad de revalorización.
- Herramientas educativas de finanzas: mostrar en una interfaz web cómo un modelo autorregresivo proyecta velas futuras a partir de un histórico, con la ventaja de que todo el cómputo ocurre localmente.
- Backtesting reproducible sin fuga de información: la receta leak-free y la partición temporal estricta permiten reutilizar el modelo como referencia en experimentos de validación temporal sobre datos taiwaneses.
- Prototipado rápido de estrategias cuantitativas: al no requerir GPU ni infraestructura de servidor, un investigador puede cargar el ONNX en un notebook o en una página web y evaluar hipótesis sobre datos diarios ajustados.
- Auditoría anti-drift frente a random walk: usar el modelo como componente de un pipeline que compare sus pronósticos con un baseline random-walk para detectar sesgos de tendencia (la model card reporta pendiente de drift de +0,031 frente a -0,099 del baseline en lookback 40K).

## Benchmarks y rendimiento

La model card publica una auditoría out-of-sample y frente a random walk (RW) con dos ventanas de lookback:

| Lookback | Modelo | Pendiente RW sin drift (0=ideal) | Deriva alcista media RW | Sensibilidad a media normalizada (<=1x ideal) | Precisión direccional OOS 10d | MAPE OOS 10d | RankIC OOS 10d |
|---|---|---|---|---|---|---|---|
| 40K | Baseline | -0,099 | +0,46 % | 0,95x | 50,42 % | 6,296 % | -0,0058 |
| 40K | Kronos-mini-tw | +0,031 | +1,27 % | 0,21x | 52,92 % | 6,277 % | +0,0639 |
| 90K | Baseline | -0,183 | -1,50 % | 1,94x | 52,50 % | 6,410 % | +0,0229 |
| 90K | Kronos-mini-tw | -0,039 | -0,28 % | 0,20x | 51,25 % | 6,491 % | +0,0209 |

Paridad ONNX frente al modelo original (extracto de `manifest.json`):

| Lookback | tok_exact | dec_mae | s1_cos | s1_top1 | s2_cos | s2_top1 |
|---|---|---|---|---|---|---|
| L40 | 1,0 | 0,0 | 0,99987 | 1,0 | 0,99999 | 0,5 |
| L90 | 1,0 | 0,0 | 0,99988 | 0,5 | 0,99999 | 0,5 |
| L105 | 1,0 | 0,0 | 0,99994 | 1,0 | 0,99999 | 1,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto completo ocupa 23,05 MB en disco (tokenizador fp32 + decodificadores uint8 dinámico), por lo que la huella en memoria es del orden de decenas de MB.
- GPU recomendadas: no aplica; el objetivo declarado es la inferencia en navegador con onnxruntime-web, sin GPU dedicada.
- Cabe en cualquier equipo consumer: al ejecutarse en el navegador del cliente, funciona en CPU de portátiles y móviles modernos.
- Opciones de despliegue: onnxruntime-web (principal), y en principio cualquier runtime compatible con ONNX (onnxruntime, etc.), aunque la model card solo documenta el despliegue web.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOS 10d (dir. acc / RankIC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kronos-mini-tw ONNX (este) | no disponible | no disponible (lookback 40K–105K) | 52,92 % / +0,0639 (L40); 51,25 % / +0,0209 (L90) | MIT | Hugging Face, ONNX para navegador |
| Baseline random walk (referencia en model card) | no aplica | no aplica | 50,42 % / -0,0058 (L40); 52,50 % / +0,0229 (L90) | no aplica | Referencia interna de la auditoría |
| NeoQuasar/Kronos-mini (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| NeoQuasar/Kronos-Tokenizer-2k | no disponible | no disponible | no disponible (es tokenizador) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos Kronos afinados por región o de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en acciones y ETF taiwaneses (TWSE/TPEX); su uso fuera de ese mercado o de velas diarias ajustadas no está validado.
- La precisión direccional out-of-sample a 10 días es modesta (51–53 %), solo ligeramente superior al azar; no debe usarse como única señal de inversión.
- El MAPE out-of-sample a 10 días ronda el 6,3–6,5 %, lo que implica errores de magnitud considerables en los pronósticos.
- La sensibilidad a la media normalizada es muy baja (0,20–0,21x frente al ideal 1x), lo que puede indicar infra-reacción a cambios de nivel en la serie.
- La deriva alcista media frente a random walk es de +1,27 % en lookback 40K, superior al baseline (+0,46 %), lo que sugiere un posible sesgo alcista residual pese a la corrección anti-drift.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño registrado es 0,0 GB, lo que sugiere que los artefactos podrían no estar subidos o que el repositorio es muy reciente; conviene verificar la disponibilidad real de los ficheros ONNX antes de integrarlo.
- No se documentan sesgos de idioma ni de dominio textual porque el modelo no procesa texto.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantía explícita sobre la calidad o idoneidad de los pronósticos financieros.
- No se han publicado requisitos de hardware, latencia ni throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JONATHAN-74/kronos-mini-tw-onnx
- Modelo base: https://huggingface.co/NeoQuasar/Kronos-mini
- Tokenizador base: https://huggingface.co/NeoQuasar/Kronos-Tokenizer-2k
- Repositorio Kronos (referenciado en la model card): https://github.com/shiyu-coder/Kronos
- Issues citadas en la model card: https://github.com/shiyu-coder/Kronos/issues/84 y https://github.com/shiyu-coder/Kronos/issues/422 y https://github.com/shiyu-coder/Kronos/issues/423
