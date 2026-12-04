# Dhruvnimesh/glm-5.3-flash-25m-from-scratch

## Resumen

GLM-5.3-Flash 25.7M (From Scratch) es un modelo de lenguaje de pequena escala (25,7 millones de parametros) con arquitectura de atencion hibrida y mezcla de expertos (MoE), entrenado desde inicializacion aleatoria sobre un corpus sintetico de codigo Python. Lo desarrolla el usuario independiente Dhruvnimesh como parte de una reproduccion educativa y extension del proyecto GLM-5.3-Flash from-scratch de Vuk Rosic. No es un modelo de produccion ni una version real de la familia GLM de Zhipu AI, sino un experimento de investigacion sobre validacion estadistica, integracion multimodal de vision y analisis mecanicista de fallos de decodificacion en modelos pequenos.

El modelo combina 12 capas (9 de atencion lineal y 3 de atencion dispersa con agregacion), enrutamiento MoE con 8 expertos y seleccion top-2 mas un experto compartido, y cuatro flujos residuales aprendidos (HyperConnection). Usa un tokenizador de bytes UTF-8 crudos con vocabulario de 260 simbolos y una longitud de contexto de solo 192 tokens. El autor reporta un 95,3 % de Pass@1 en modo greedy sobre 8 familias de funciones y un 96,9 % de Pass@1 con Best-of-16 en un benchmark de codigo reservado.

Su relevancia es fundamentalmente educativa y metodologica: sirve para estudiar el comportamiento de arquitecturas MoE hibridas a escala minima, medir el efecto de tecnicas de muestreo y analizar por que fallan los decodificadores en modelos pequenos. No debe confundirse con un modelo de chat o de codigo utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion dispersa con agregacion, mezcla de expertos (MoE) |
| Parametros totales | 25.730.592 |
| Parametros activos | 9.805.344 por token |
| Longitud de contexto | 192 tokens |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en `model.pt`) |
| Idiomas soportados | no disponible (entrenado sobre codigo Python sintetico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`), configuracion en `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas que alterna 9 capas de atencion lineal con 3 capas de atencion dispersa con agregacion (gathered-sparse attention). Incorpora un MoE con 8 expertos, seleccion top-2 mas un experto compartido, y cuatro flujos residuales aprendidos denominados HyperConnection. El tokenizador opera sobre bytes UTF-8 crudos con un vocabulario de 260 entradas, lo que elimina dependencia de vocabularios BPE y permite representar cualquier byte, a costa de secuencias mas largas.

El entrenamiento parte de inicializacion aleatoria sobre un corpus sintetico de Python, sin datos naturales. El autor menciona tecnicas de aprendizaje por refuerzo en las etiquetas del repositorio y una extension de vision con un codificador fiel a GLM que alcanza un 51 % de precision en un piloto multimodal de 25,7M. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion principal es la combinacion de atencion hibrida, MoE y flujos residuales multiples a una escala muy reducida, pensada para analisis mecanicista.

## Capacidades

- Generacion de codigo Python en familias de funciones sinteticas y restringidas (8 familias evaluadas).
- Razonamiento de un solo paso dentro de secuencias de hasta 192 tokens.
- Muestreo Best-of-16 para mejorar la precision en tareas de codigo.
- Extension experimental de vision con un codificador multimodal (51 % de precision en el piloto).
- Analisis de fallos de decodificacion y validacion estadistica como caso de estudio.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el entrenamiento es exclusivamente sobre Python sintetico.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigacion educativa sobre MoE: permite estudiar como se distribuye la carga entre 8 expertos con top-2 mas experto compartido en un modelo de 25,7M, util para docencia y publicaciones sobre enrutamiento.
- Analisis mecanicista de fallos de decodificacion: su contexto de 192 tokens y su tokenizador de bytes facilitan aislar por que un decodificador greedy falla en secuencias cortas, replicando experimentos controlados.
- Validacion de tecnicas de muestreo: el autor reporta 95,3 % con greedy y 96,9 % con Best-of-16, lo que lo convierte en banco de pruebas para comparar estrategias de seleccion de candidatos en tareas de codigo.
- Reproduccion de arquitecturas hibridas: sirve para verificar implementaciones de atencion lineal combinada con atencion dispersa y flujos residuales HyperConnection antes de escalar a modelos mayores.
- Piloto de integracion multimodal: el codificador de vision experimental permite estudiar el acoplamiento vision-lenguaje a escala minima con un 51 % de precision reportado.
- Docencia en cursos de LLM: su tamano (0,1 GB de repositorio) y licencia MIT permiten desplegarlo en portatiles y analizar pesos y activaciones sin infraestructura especial.
- Pruebas de pipelines de evaluacion: sirve como modelo de referencia para validar arneses de benchmark de codigo antes de aplicarlos a modelos de mayor tamano.

## Benchmarks y rendimiento

| Benchmark | Resultado | Metodo |
|---|---|---|
| Pass@1 en 8 familias de funciones | 95,3 % | Greedy, solo pretraining |
| Pass@1 en benchmark de codigo reservado | 96,9 % | Best-of-16 sampling |
| Precision multimodal (piloto de vision) | 51 % | Integracion vision-lenguaje a 25,7M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden de la model card del autor y corresponden a un corpus sintetico, por lo que no son comparables con evaluaciones sobre datos naturales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (25,7M de parametros, aproximadamente 103 MB en fp32 y 51 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoria de iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio solo incluye pesos PyTorch (`model.pt`) y requiere el codigo de inferencia del repositorio companion en GitHub; no hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 25,7M con contexto de 192 tokens, la inferencia en CPU es viable en milisegundos por secuencia, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash 25.7M (From Scratch) | 25,7M totales / 9,8M activos | 192 tokens | MIT | Pesos PyTorch en Hugging Face |
| Proyecto original GLM-5.3-Flash from-scratch (Vuk Rosic) | no disponible | no disponible | no disponible | Repositorio GitHub |
| Modelos de codigo pequenos tipo CodeParrot-small o SantaCoder | 110M-1,1B | 512-2048 tokens | variable | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada. La comparacion con modelos de codigo de mayor tamano no es directa porque este modelo se entrena sobre datos sinteticos y no sobre corpus naturales.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre un corpus sintetico de Python; no generaliza a lenguaje natural ni a otros lenguajes de programacion.
- Contexto de solo 192 tokens, insuficiente para la mayoria de tareas reales de codigo o conversacion.
- Tokenizador de bytes UTF-8 crudos con vocabulario de 260: las secuencias se alargan y el modelo no aprovecha subpalabras frecuentes.
- Riesgo elevado de alucinacion y de generar codigo sintacticamente valido pero semanticamente incorrecto fuera de las 8 familias de funciones evaluadas.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Idiomas soportados no documentados; no se recomienda su uso en castellano ni en tareas multilingues.
- Licencia MIT permite uso comercial, pero el modelo no tiene calidad suficiente para produccion; se recomienda solo con fines educativos e investigadores.
- Requiere codigo de inferencia externo del repositorio companion; no es plug-and-play con frameworks estandar.
- Los resultados de benchmarks del autor proceden de un corpus sintetico y no son comparables con evaluaciones estandar.
- Sesgos conocidos: no documentados; al entrenarse sobre datos sinteticos, los sesgos sociales son limitados pero puede heredar sesgos del generador del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dhruvnimesh/glm-5.3-flash-25m-from-scratch
- Repositorio companion de inferencia: https://github.com/karmagodjs/glm-5.3-flash-research-extensions
- Proyecto original de Vuk Rosic: https://github.com/vukrosic/glm-5.3-flash-from-scratch
