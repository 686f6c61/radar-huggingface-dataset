# MizanBench/ALLaM-7B-Think-AR

## Resumen
ALLaM-7B-Think-AR es un modelo de razonamiento en arabe de 7.000 millones de parametros, publicado por MizanBench (Rolu Labs Research) y obtenido mediante post-entrenamiento controlado del modelo base humain-ai/ALLaM-7B-Instruct-preview. Su objetivo es que el razonamiento interno (bloque entre etiquetas think) se realice de forma nativa en arabe, en lugar de pivotar al ingles, con el fin de evitar la perdida de calidad en tareas ligadas a la lengua arabe como la ortografia, el abjad oriental, el derecho laboral saudi, la herencia (mirath) o el zakat.

La arquitectura es un transformer causal con tokenizador SentencePiece exportado como PreTrainedTokenizerFast compatible con OALL, 7.000.559.616 parametros totales, licencia Apache 2.0 y pesos en safetensors (repositorio de 14,0 GB). Soporta arabe e ingles, tiene una ventana de contexto que no se detalla en la informacion disponible y esta orientado a generacion de texto conversacional con modo de razonamiento explicito.

Es relevante porque demuestra una receta reproducible de RLVR (RL con verificador) en arabe: SFT de arranque en frio con etiquetas think en arabe mas GRPO con recorte y una recompensa compuesta por verificador exacto, pureza de escritura arabe en el bloque think y formato, con resultados medidos en MizanBench-Test, Arabic-GSM8K y evaluaciones OOD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia LLaMA, modelo base ALLaM-7B-Instruct-preview) |
| Parametros totales | 7.000.559.616 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
Se trata de un transformer causal denso de 7.000 millones de parametros partido del checkpoint instructivo de ALLaM. El post-entrenamiento tiene dos fases: (1) SFT de arranque en frio 1-a-1 para inducir un bloque de razonamiento entre etiquetas think escrito en arabe nativo; y (2) GRPO en linea ("Online Clipped-Surrogate GRPO") con una recompensa conjunta definida como R(y) = 1,00 * r_exact_verifier(visible) + 0,15 * r_ar_think_purity(ar_ratio >= 0,90) + 0,05 * r_format(y). Es decir, la recompensa principal es un verificador deterministico y exacto sobre la respuesta visible, complementado por un termino de pureza de escritura arabe dentro del bloque think y otro de formato.

Los conjuntos de datos citados son MizanBench/ArabRLVR-Test e IFM/Arabic-gsm8k_verified para la parte de RLVR. El tokenizador se exporta como PreTrainedTokenizerFast con model_input_names ["input_ids", "attention_mask"], sin sp_model_kwargs y con paridad bit a bit respecto al SentencePiece del modelo base, lo que segun el autor asegura compatibilidad con OALL. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en arabe e ingles con modo de razonamiento explicito en etiquetas think.
- Razonamiento aritmetico y resolucion de problemas matematicos en arabe (evaluado en Arabic-GSM8K y ArMATH).
- Razonamiento y conocimiento normativo saudita: derecho laboral, herencia (mirath) y zakat.
- Ortografia y transliteracion arabes, incluido el abjad oriental, sin corrupcion por pivotar al ingles.
- Cumplimiento de instrucciones con restricciones verificables en arabe (IFEval en arabe: 95,0% en la evaluacion reportada).
- Razonamiento en un solo paso con razonamiento intermedio acotado: 262,9 tokens por problema resuelto, 99,8% de bloques think cerrados correctamente y 0,2% de truncamiento.
- No se documentan capacidades de vision, audio ni soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso
- Calculo de indemnizaciones y prestaciones laborales en Arabia Saudi: el modelo razona sobre la normativa (por ejemplo, la articulacion sobre indemnizacion por fin de servicio) citando el articulo aplicable y operando con la cifra de salario y anos de servicio dentro del bloque think en arabe; en la particion especifica de laboral saudita obtuvo 15/20, lo que lo hace adecuado para asistentes de RR. HH. en entornos arabofonos.
- Reparto de herencia (mirath) como ayuda de calculo: el modelo descompone cuotas y proporciones legales en arabe nativo, reduciendo errores de transcripcion de terminos tecnicos (faraid) que suelen aparecer cuando el razonamiento se hace en ingles y se traduce despues.
- Cumplimiento de instrucciones con formato estricto en arabe: generacion de respuestas sujetas a restricciones verificables (longitud, formato de lista, palabras prohibidas) para pipelines de generacion de contenido, donde el modelo alcanza el 95,0% en IFEval en arabe.
- Educacion y tutoria en matematicas para estudiantes arabofonos: resolucion de problemas de tipo GSM8K con explicacion razonada en arabe, usando 262,9 tokens por problema resuelto, lo que abarata la inferencia respecto al modelo base (428,9 tokens).
- Normalizacion y tratamiento de texto arabe con abjad y variantes ortograficas: verificacion y correccion de transliteraciones y numeracion abjad en contenidos historicos o religiosos, ambito donde el pivot al ingles degrada la salida y el modelo nativo evita esa corrupcion.
- Base para destilacion y evaluacion comparativa en arabe: por su licencia Apache 2.0 y sus resultados publicados con pruebas estadisticas (McNemar exacto), sirve como referencia reproducible para otros equipos que entrenen razonadores en lenguas minoritarias o de bajos recursos.
- Evaluacion de sistemas de razonamiento en produccion regional: el modo think cerrado en el 99,8% de los casos y un truncamiento del 0,2% permiten integrarlo en pipelines con ventana de salida acotada (640 tokens en el ejemplo de la model card) sin tolerar respuestas cortadas.

## Benchmarks y rendimiento

Evaluacion cero fugas en bf16 y decodificacion voraz (do_sample=False):

| Modelo | MizanBench-Test (160) | Arabic-GSM8K (200) | ArMATH OOD (200) | OALL/Arabic_EXAMS OOD (537) | Media macro | Think AR interno | Tokens por problema resuelto | Truncamiento |
|---|---|---|---|---|---|---|---|---|
| Base ALLaM-7B-Instruct-preview | 23,12% (37/160) | 55,50% | 82,50% | 54,56% | 53,92% | Arabe directo | 428,9 | 7,9% |
| Controlled EN-Pivot think SFT | 55,62% (89/160) | 58,50% | 81,50% | 54,75% | 62,59% | 0,2% | 299,0 | 0,7% |
| Native-AR think SFT | 49,38% (79/160) | 56,50% | 78,50% | 54,19% | 59,64% | 100,0% | 322,1 | 1,8% |
| ALLaM-7B-Think-AR (SFT+GRPO) | 55,62% (89/160) | 56,00% | 78,50% | 54,75% | 61,22% | 100,0% | 262,9 | 0,2% |

Resultados destacados reportados por el autor (pruebas McNemar exactas de dos colas):

| Prueba | Resultado | Ganancia frente a base | Significacion |
|---|---|---|---|
| MizanBench-Test (n=160) | 55,62% | +32,50 pp (+57 / -5) | p = 3,07e-12 |
| Laboral saudita / Mirath / Zakat (n=20) | 75,0% (15/20) | +70,0 pp | p = 0,0005 |
| Abjad oriental y ortografia arabe (n=20) | 50,0% (10/20) | +40,0 pp frente a pivot al ingles | p = 0,0215 |
| IFEval en arabe (n=20) | 95,0% (19/20) | Supera baselines de API frontier de 428B (70%) | No reportado |
| OALL/Arabic_EXAMS (n=537) | 54,75% | +0,19 pp | p = 1,0000 |
| GRPO frente a SFT nativo en laboral saudita (n=20) | 75,0% frente a 50,0% | +30,0 pp | p = 0,0312 |

## Requisitos de hardware
- Inferencia en bf16: el repositorio ocupa 14,0 GB, por lo que se necesita aproximadamente esa cantidad de VRAM para cargar los pesos completos en precision bf16 (mas memoria para elite de contexto y KV cache).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S/A6000 de 48 GB para bf16 en un solo dispositivo; en consumer GPU, RTX 4090 (24 GB) o similares con 24 GB permiten bf16 con holgura de KV cache limitada y admiten cuantizacion a 8 o 4 bits para reducir requisitos, aunque la informacion disponible no documenta checkpoints cuantizados.
- Despliegue: compatible con transformers y text-generation-inference (tags text-generation-inference y endpoints_compatible); no se documentan recetas propias para llama.cpp, Ollama o vLLM, pero al ser una arquitectura de la familia LLaMA son compatibles en la practica con esos motores previa conversion de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de coste computacional, el modelo consume 262,9 tokens por problema resuelto, un 38,7% menos que el modelo base (428,9 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MizanBench-Test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALLaM-7B-Think-AR (este) | 7.000.559.616 | No disponible | 55,62% | Apache 2.0 | Hugging Face MizanBench |
| humain-ai/ALLaM-7B-Instruct-preview | 7B | No disponible | 23,12% | No disponible en la informacion aportada | Hugging Face humain-ai |
| Controlled EN-Pivot think SFT (variante del mismo autor) | 7B | No disponible | 55,62% | Apache 2.0 | Repositorios del autor |
| Rahimiqbal/Rolu-Arabic-9B-v2 | 9B | No disponible | No disponible | No disponible | Hugging Face Rahimiqbal |

Nota: no se dispone de datos de benchmarks de Rolu-Arabic-9B-v2 en la informacion proporcionada; la model card lo menciona como modelo insignia de 9B del mismo autor, sin cifras comparativas.

## Limitaciones y advertencias
- El beneficio nativo en razonamiento en arabe no es uniforme: frente al SFT con pivot al ingles, el modelo nativo obtiene la misma puntuacion en MizanBench-Test (55,62%) pero queda por debajo en Arabic-GSM8K (56,00% frente a 58,50%) y en ArMATH OOD (78,50% frente a 81,50%), ademas de quedar 1,37 pp por debajo de la mejor variante en la media macro (61,22% frente a 62,59%).
- Riesgo de alucinacion en contenido normativo y religioso: los resultados en laboral saudita, mirath y zakat se basan en 20 ejemplos, por lo que sus porcentajes tienen alta varianza; no deben tomarse como sustituto de validacion profesional en asesoramiento legal o financiero.
- Restriccion de idiomas: solo se declaran arabe e ingles; el rendimiento en otras lenguas no ha sido evaluado y no es un objetivo del modelo.
- Longitud de contexto no documentada, lo que impide planificar tareas de contexto largo y obliga a validar empíricamente el limite real de tokens de entrada.
- El entrenamiento con SFT y GRPO puede introducir sesgos derivados de los conjuntos de datos de RLVR (MizanBench/ArabRLVR-Test y IFM/Arabic-gsm8k_verified), cuya composicion completa no esta documentada.
- Aunque la licencia es Apache 2.0 (permite uso comercial sin restricciones de copyleft), los terminos del modelo base ALLaM-7B-Instruct-preview no se detallan en la informacion aportada y conviene verificarlos antes de desplegar en produccion.
- El modelo no documenta soporte de tool calling ni function calling, por lo que no debe asumirse en pipelines de agentes sin validacion previa.
- La precision en aleatoriedad nula (decodificacion voraz) es la reportada; con muestreo las cifras pueden variar y no hay evaluacion publicada al respecto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MizanBench/ALLaM-7B-Think-AR
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Repositorio de benchmark: https://github.com/abdulrahimiqbal/mizanbench
- Leaderboard: https://huggingface.co/spaces/MizanBench/Leaderboard
- Pagina de investigacion: https://rolulabs.xyz/research/mizanbench
- Modelo insignia de 9B del autor: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2
