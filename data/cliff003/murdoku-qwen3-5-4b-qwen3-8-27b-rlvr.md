# cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR

## Resumen
Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR es un ajuste fino de Qwen3.5-4B (4,66B parametros, de los cuales 0,33B corresponden a un codificador de vision) especializado en resolver Murdoku, un juego de puzles logicos de colocacion en tableros de n×n con pistas en lenguaje natural. Lo desarrolla el usuario cliff003 y parte de un checkpoint SFT previo (Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT) que a su vez fue destilado de Qwen3.8-27B como profesor. El modelo juega a traves de tres herramientas: una interfaz `murdoku` para manipular el tablero, una memoria persistente entre vaciados de contexto y un sandbox de Python con NumPy, SciPy y OR-Tools.

El entrenamiento RLVR consistio en 25 pasos pilotos de policy gradient con recompensa verificable estilo GRPO, con una recompensa de 0,2 × precision de colocacion + 0,8 × resolucion estricta. En MurdokuBench resuelve 781 de 1.000 puzles de test (frente a 753 del checkpoint SFT de partida y 41 del Qwen3.5-4B base), aunque la mejora sobre el SFT no es estadisticamente significativa (p = 0,13 en McNemar exacto). Es un especialista muy estrecho: solo entrena con episodios de Murdoku, espera el harness de herramientas de Murdoku Lab y sus capacidades generales no se han evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 con codificador de vision (0,33B parametros de vision) |
| Parametros totales | 4.539.265.536 (4,54B en safetensors publicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (se vacia a 32.768 al superar 49.152 durante la evaluacion) |
| Tipos de cuantizacion | bf16 (safetensors publicado); no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en un unico archivo, bf16 (repo de 9,1 GB) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino por RLVR de Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT, que a su vez parte de Qwen/Qwen3.5-4B (4,66B parametros incluyendo el codificador de vision) y fue destilado de Qwen/Qwen3.8-27B. El proceso RLVR consistio en 25 pasos de policy gradient recortado estilo GRPO sobre tokens propios del estudiante, con ventaja igual a recompensa menos media del grupo, sin estandarizacion, sin termino KL y sin bonus de entropia. La recompensa se calcula con el verificador exacto al terminar el episodio: 0,2 × precision de colocacion + 0,8 × resolucion estricta. Los datos de entrenamiento fueron 25 pasos de 4 puzles nuevos por paso (segundo lote barajado de la misma generacion usada en SFT, sin puzles de MurdokuBench) con 4 episodios por puzle, todos conservados. Optimizador AdamW con lr constante 2e-6, weight decay 0,01, clip epsilon 0,004 (dual clip 3), una actualizacion por paso. Durante el entrenamiento, los episodios fueron de hasta 40 turnos y 32.768 tokens generados por turno (81.920 en los pasos 1-7). El entrenamiento se ejecuto con el lanzador de Agent Horizon sobre veRL, en 4 slices de 48 GB de NVIDIA RTX PRO 6000 Blackwell (98 slice-hours mas 8 para un smoke test). El cambio de pesos respecto al SFT es muy pequeno: L2 relativo de 0,0017, alrededor de 1/17 del cambio que hizo SFT sobre la base, y el 39,6% de los pesos del modelo de lenguaje difieren tras redondear a bf16.

## Capacidades
- Resolucion de puzles logicos Murdoku mediante razonamiento por turnos con llamadas a herramientas.
- Uso de tool calling con tres herramientas especificas: `murdoku` (mostrar tablero, colocar, quitar y marcar personas, comprobar reglas basicas y enviar respuesta), `memory` (notas persistentes que sobreviven al vaciado de contexto) y `run_python` (sandbox con NumPy, SciPy y OR-Tools).
- Razonamiento en modo thinking (etiquetas think) con presupuestos de tokens y turnos configurables.
- Ejecucion de codigo Python en sandbox con timeout de 120 s por llamada.
- Juego de episodios multi-turno con hasta 50 turnos por puzle y vaciado de contexto automatico.
- Capacidad de vision declarada en metadatos (pipeline image-text-to-text), aunque la model card indica explicitamente que la entrada usada es solo texto en ingles.
- Computo en tableros de 6×6 hasta 9×9 con exito apreciable; tableros de 10×10 a 24×24 (ladder) con resultado 0.

## Casos de uso
- Evaluacion de pipelines de RLVR con recompensas verificables: sirve como referencia reproducible de como montar un piloto GRPO con verificador exacto sobre un entorno de herramientas; el repo publica metodo, hiperparametros y hardware (veRL, Agent Horizon, slices Blackwell).
- Investigacion sobre destilacion y ajuste fino en entornos de agentes con herramientas restringidas: al ser un especialista estrecho con datos y harness controlados, permite medir efectos de RLVR sobre un checkpoint SFT sin ruido de tareas generales.
- Generacion de agentes para juego y puzles: el modelo sabe interactuar con una interfaz de tablero y memoria persistente, y puede adaptarse como plantilla para otros puzles logicos con herramientas similares.
- Test de harness y de parsers de tool calling: la evaluacion publica usa vLLM 0.31.0 con `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`, de modo que el modelo es un banco de pruebas realista para verificar integracion de esos parsers antes de desplegar modelos mayores.
- Benchmark de contexto largo en agentes: los episodios de evaluacion alcanzan 300k tokens generados por puzle con vaciado de contexto a 32.768, util para probar estrategias de gestion de memoria en agentes.
- Analisis educativo de resolucion de puzzles: con 781/1.000 puzles de 6×6 a 9×9 resueltos, sirve como demostracion de razonamiento estruturado con uso de codigo en sandbox, aunque no supera al checkpoint SFT de partida en terminos significativos.

## Benchmarks y rendimiento

MurdokuBench (pista de texto; cada modelo juega cada puzle una vez; solo cuenta si la colocacion y el asesino coinciden con la unica solucion). Intervalo de Wilson al 95% entre parentesis:

| Conjunto | Este modelo | Qwen3.5-4B sin entrenar | Profesor Qwen3.8-27B |
|---|---|---|---|
| Test: 1.000 puzles clasicos, 6×6 a 9×9 | 781 (75,4-80,6%) | 41 | 987 |
| 6×6 (de 300) | 266 | 25 | 296 |
| 7×7 (de 300) | 246 | 14 | 297 |
| 8×8 (de 200) | 145 | 2 | 195 |
| 9×9 (de 200) | 124 | 0 | 199 |
| Ladder: 60 tableros, 10×10 a 24×24 | 0 | 0 | 35 |
| Dev: 300 puzles retenidos de la generacion de entrenamiento | 225 | 12 | no disponible |

Comparaciones directas frente al checkpoint SFT de partida (Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT): test 781 frente a 753 (McNemar exacto p = 0,13); dev 225 frente a 225; ladder 0 frente a 2 (p = 0,5); subconjunto lite con packs hechos a mano 152 frente a 142 (p = 0,25) y con nombres de preset sin formato 124 frente a 120 (p = 0,72). Ninguna diferencia es estadisticamente significativa. Del total de 1.000 episodios de test, el modelo envio respuesta en 787, agoto los turnos en 212 y alcanzo el limite de generacion en 1.

No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Inferencia en bf16: el repo oficial ocupa 9,1 GB en safetensors, de modo que se necesita una GPU con mas de ~10-12 GB de VRAM para cargar el modelo en bf16 con la cache de contexto adicional.
- Cabe en GPU de consumo: si, en cualquier RTX con 16 GB o mas (por ejemplo RTX 4090, RTX 5080) en bf16 con contexto moderado; cuantizaciones a 8 o 4 bits no se publican para este modelo, pero un Qwen3.5-4B en GGUF cabria en 8 GB.
- GPU de evaluacion publicada: NVIDIA H100/H200 para test y ladder, y slices de 48 GB de RTX PRO 6000 Blackwell para repeticiones lite y entrenamiento.
- Despliegue servido: vLLM 0.31.0 recomendado por el autor, con `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`. Tambien es cargable con transformers segun la libreria declarada en el Hub.
- Latencia y throughput concretos: no disponibles en la informacion proporcionada. Se sabe que cada puzle puede tardar hasta 4 horas en el protocolo de evaluacion (hasta 50 turnos, 81.920 tokens por turno, 300k por puzle).
- Entrenamiento reproducido: 98 slice-hours mas 8 de smoke test sobre 4 slices de 48 GB de RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MurdokuBench test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR (este) | 4,54B | 131.072 | 781/1.000 | Apache-2.0 | Hugging Face, transformers |
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT | 4,54B | 131.072 | 753/1.000 | Apache-2.0 | Hugging Face |
| Qwen3.5-4B sin entrenar | 4,66B | 131.072 | 41/1.000 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (profesor) | ~27B (no desglosado en la informacion) | no disponible en la informacion | 987/1.000 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias
- Especialista muy estrecho: solo se ha entrenado con episodios de Murdoku, espera el harness de herramientas y los prompts de Murdoku Lab, y sus capacidades generales no se han evaluado.
- Ingles unicamente; la entrada usada durante el entrenamiento y la evaluacion es solo texto, pese a que el pipeline declarado sea image-text-to-text.
- Frustracion en tableros grandes: 0/60 en el ladder de 10×10 a 24×24, frente a 35/60 del profesor Qwen3.8-27B.
- Mejora no significativa sobre el SFT de partida (p = 0,13 en test, p = 0,5 en ladder); el autor indica que para la mayoria de propositos el checkpoint SFT es equivalente.
- Riesgo de alucinacion en razonamiento no disponible como dato; el modelo aborta en 212 de 1.000 episodios por agotar turnos, lo que indica que puede entrar en bucles largos sin converger.
- La cuantizacion a formatos de menor precision (GGUF, AWQ, GPTQ) no esta publicada; cualquier cuantizacion corre por cuenta del usuario.
- Requiere configurar correctamente los parsers de tool calling y reasoning en vLLM (qwen3_xml, qwen3); de lo contrario fallara la integracion.
- Licencia Apache-2.0 permite uso comercial y modificacion, pero el modelo solo es util en dominios muy acotados; su uso en produccion generalista no esta respaldado por evaluaciones.

## Enlaces
- Hugging Face: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR
- Checkpoint SFT de partida: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT
- Codigo y resultados de MurdokuBench: https://github.com/cliff003/murdoku-bench
- Conjuntos de problemas de MurdokuBench: https://huggingface.co/datasets/EverywhereSafety/murdoku-bench
- Murdoku Lab (implementacion independiente de reglas): https://github.com/EverywhereSafety/murdoku-lab
- Juego original Murdoku: https://murdoku.com
