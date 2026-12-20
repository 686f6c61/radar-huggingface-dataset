# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2` (abreviado PM2-CODE en la model card) es un modelo de lenguaje experimental de tipo *conservative language model* desarrollado por el usuario dimitarpg13 dentro del proyecto Semantic Simulation. No es un transformer: se trata de un modelo sin atencion (*attention-free*) basado en un potencial escalar y mecanica lagrangiana, con dinamica de segundo orden y dos pozos de modo Poisson (PM2-PMX16), entrenado sobre codigo Python del corpus CodeParrot.

Forma parte de un estudio de ablacion pre-registrado (*ladder study*) que compara, con presupuesto de tokens identico (315.392.000 tokens) y por pares emparejados por paso, modelos de primer y segundo orden, con y sin pozos de modo Poisson. La relevancia de esta ficha es metodologica: el modelo sirve como evidencia empirica sobre si la dinamica de segundo orden (velocidad e inercia) aporta ventaja frente a la de primer orden en una arquitectura conservativa.

El modelo tiene dimension de representacion d = 384, 2 pozos y 16 modos por pozo, y se distribuye en formato PyTorch con un tamano de repositorio de 0,3 GB. Su perplexity de validacion asentada en el bloque 512 es 5,7113 sobre los primeros 2 millones de tokens de validacion de CodeParrot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer, sin atencion, con potencial escalar lagrangiano, dinamica de segundo orden, integrador BAOAB y geometria riemanniana (metrica de Jacobi); 2 pozos Poisson-mode (PM2) y 16 modos por pozo (PMX16) |
| Parametros totales | no disponible (dimension d = 384, 2 capas segun el identificador `d384-l2`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia *semsimula* de modelos conservativos: en lugar de atencion por producto escalar, modela la generacion como un sistema fisico con un potencial escalar y, en esta variante, dinamica de segundo orden (con velocidad e inercia) integrada mediante el esquema BAOAB. Incorpora dos pozos de modo Poisson (*Poisson-mode registers*) con 16 modos cada uno, descritos en la model card como un potencial gaussiano anisotropo, y formulaciones de geometria riemanniana con geodesicas y metrica de Jacobi. La inferencia se anuncia como de memoria constante (*constant-memory-inference*), rasgo propio de las arquitecturas sin atencion.

El entrenamiento se realizo en una sola sesion sobre exactamente 315.392.000 tokens de Python de CodeParrot (19.250 pasos x 32 x 512), con el calendario WSD de la escalera: 16.250 pasos con el schedule y 3.000 pasos adicionales al learning rate minimo. Los cuatro modelos de codigo de la comparativa parten del paso 0 con semilla 0 y sobre los mismos lotes, de modo que las evaluaciones estan emparejadas paso a paso (la correlacion de cambios entre pasos de este par es 0,987). El estudio estaba pre-registrado antes de entrenar ningun brazo de codigo.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`) en ingles.
- Modelado de lenguaje sobre codigo Python, con perplexity de validacion de 5,7113 en bloques de 512 tokens.
- Inferencia con memoria constante, al no emplear atencion.
- Capacidad de investigacion: sirve como brazo de ablacion controlado en el estudio de primer frente a segundo orden.
- No se documentan soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo permite reproducir la comparacion emparejada por paso frente a su gemelo de primer orden (FO-b-PM2-CODE, 5,62) y frente al modelo sin pozos (SO-CODE, 6,00), con presupuesto de tokens identico.
- Estudio de mecanismos de regularizacion estructural: los pozos Poisson-mode reducen la perplexity un 4,7 % respecto al modelo sin pozos en codigo, por lo que el modelo sirve para analizar como afectan los pozos a la dinamica de entrenamiento.
- Benchmarking de modelos conservativos: al estar evaluado sobre los primeros 2 millones de tokens de validacion de CodeParrot con split a nivel de fichero, se puede usar como referencia reproducible en experimentos de modelado de codigo a pequena escala.
- Analisis de eficiencia de memoria: su naturaleza sin atencion y de memoria constante lo hace adecuado para estudiar el coste de inferencia en secuencias largas en entornos con memoria limitada.
- Docencia y divulgacion: como ejemplo funcional de modelo de lenguaje basado en mecanica lagrangiana y geometria riemanniana, con codigo y notas de pre-registro publicas.
- Exploracion de dinamica de segundo orden: permite medir el efecto de la inercia en la convergencia (el gemelo de primer orden lidera por un 1,6 % en este par).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto | Notas |
|---|---:|---|---|
| Perplexity de validacion (bloque 512, asentada) | 5,7113 | CodeParrot clean (Python), split validation | Media de las tres evaluaciones de 500 pasos en el bloque 512 (pasos 18.000, 18.500 y 19.000: 5,60, 5,73 y 5,80); mejor valor 5,60 en el paso 18.000 |

Comparativas declaradas en la model card (mismos 315M tokens y mismo calendario):

| Modelo | Orden | Pozos | Perplexity | Diferencia frente a PM2-CODE |
|---|---|---|---:|---:|
| PM2-CODE (este modelo) | Segundo | 2 | 5,71 | — |
| FO-b-PM2-CODE | Primero | 2 | 5,62 | −1,6 % |
| SO-CODE | Segundo | 0 | 6,00 | +4,7 % (este modelo mejor) |
| FO-b-CODE | Primero | 0 | 6,55 | +9,2 % |
| GPT-2 emparejado (d = 384, L = 8) | Transformer | — | 4,96 | Este modelo esta un 15,1 % por detras |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,3 GB en precision de entrenamiento, la huella en inferencia es pequena y cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, previsiblemente en cualquier RTX moderna; no se especifican modelos concretos.
- Opciones de despliegue: la model card solo indica `pytorch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PM2-CODE (este modelo) | no disponible (d = 384, 2 capas) | no disponible | 5,71 | CC-BY-4.0 | Hugging Face |
| FO-b-PM2-CODE | no disponible | no disponible | 5,62 | CC-BY-4.0 | Hugging Face |
| SO-CODE | no disponible | no disponible | 6,00 | CC-BY-4.0 | Hugging Face |
| FO-b-CODE | no disponible | no disponible | 6,55 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado (d = 384, L = 8) | no disponible | no disponible | 4,96 | no disponible | No publicado en el Hub segun la model card |

## Limitaciones y advertencias

- Modelo de investigacion: entrenado con 315 millones de tokens, muy lejos de la escala de modelos de produccion; su utilidad es experimental, no de aplicacion general.
- Rendimiento inferior al de un transformer emparejado: queda un 15,1 % por detras del GPT-2 de d = 384 y L = 8 en la misma tarea y calendario.
- Su gemelo de primer orden (FO-b-PM2-CODE) obtiene mejor perplexity (5,62 frente a 5,71), por lo que la dinamica de segundo orden no aporta ventaja en este par.
- Solo ingles y solo codigo Python en el entrenamiento; no hay evidencia de generalizacion a otros idiomas o dominios.
- Riesgo de alucinacion y de generacion de codigo incorrecto: no se documentan evaluaciones funcionales (tests de ejecucion, HumanEval ni similares), solo perplexity.
- No se documenta soporte de tool calling, agentes ni cuantizacion, lo que limita su integracion en pipelines de produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no incluye garantias ni evaluaciones de seguridad.
- Los resultados del model-index estan marcados como no verificados y provienen del propio autor.
- El identificador incluye `none-norc`, sin que la model card detalle el significado de esas variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Modelo sin pozos (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo de primer orden sin pozos (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante OpenWebText con pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Variante TinyStories con pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Coleccion first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro (MS5, codigo): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
