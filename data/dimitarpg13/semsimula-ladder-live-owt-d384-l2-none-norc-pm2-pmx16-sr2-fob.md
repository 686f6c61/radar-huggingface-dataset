# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula ("Semantic Simulation"). No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, sin bloque de atencion, entrenado como un flujo de gradiente de primer orden ("first-order", etiqueta `fob`) sobre OpenWebText.

El modelo forma parte de un estudio de ablacion escalonada ("ladder study") pre-registrado que compara dinamicas de primer y segundo orden sobre la misma arquitectura y presupuesto de tokens (532,5M). En esta variante concreta, con dos pozos de modo Poisson (`pm2`) y dieciseis registros de modo (`pmx16`), el entrenamiento de primer orden alcanza una perplejidad de validacion de 53,81 en bloques de 512 tokens, ligeramente mejor que su gemelo de segundo orden (54,71) y a la par del mejor modelo conservador de la familia sin pozos (53,73).

Su relevancia es principalmente cientifica: sirve como evidencia empirica sobre si la inercia (segundo orden) aporta algo en este tipo de modelos fisicamente informados, y como referencia reproducible para quienes investigan alternativas no-transformer a los modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, basado en potencial escalar y flujo de gradiente de primer orden; sin bloque de atencion |
| Parametros totales | No disponible (dimensión interna d384 y `l2` como indicadores en el nombre; no se declara el total) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la arquitectura SemSimula (`semsimula`, `parflm`), que formula la generacion de texto como un sistema fisico conservativo: un potencial escalar anisotropo de tipo gaussiano (`anisotropic-gaussian-potential`) sobre el que se integra la dinamica mediante esquemas tipo BAOAB (`baoab`, `cfc`) y geometria riemanniana con metricas de Jacobi. No contiene bloque de atencion ni mecanismo transformer clasico (`non-transformer`, `no-attention-block`). En esta variante se incorporan dos pozos de modo Poisson (`pm2`) y dieciseis registros de modo (`pmx16`), y se entrena como flujo de gradiente de primer orden puro (`first-order`, `fob`): sin velocidad ni inercia, con los modos rigidos relajados de forma exacta.

El entrenamiento se realiza sobre OpenWebText (`Skylion007/openwebtext`), con un presupuesto de 532,5M tokens que iguala el de su gemelo de segundo orden para permitir una comparacion controlada. No se indica en la informacion disponible el uso de RLHF, DPO ni datos adicionales. La innovacion tecnica principal es el propio diseno conservativo y la ablacion pre-registrada de primer frente a segundo orden, que mide el efecto de la inercia y de los pozos Poisson bajo presupuesto de tokens emparejado (`matched-token-budget`, `live-gradients`).

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Modelado autoregresivo de secuencias con evaluacion en bloques de 512 tokens.
- Inferencia mediante integracion fisica conservativa (BAOAB, potencial escalar), en lugar de atencion.
- Uso como objeto de estudio reproducible en investigacion sobre arquitecturas no-transformer.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, modo thinking, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion comparativa sobre dinamicas de primer frente a segundo orden: el modelo se usa como punto de referencia en la tabla de ablacion del estudio "first vs second order" para medir el efecto de los pozos Poisson con presupuesto de tokens fijo.
- Estudio de modelos de lenguaje conservativos: permite reproducir el entrenamiento e inferencia de un LM basado en potencial escalar y verificar los valores de perplejidad publicados (53,81 a bloque 512).
- Benchmarking de arquitecturas no-transformer: util como linea base para comparar perplejidad en OpenWebText dentro de la propia escalera (53,81 frente a 53,73 de FO-b-PMX-K16 y 54,71 de su gemelo de segundo orden).
- Analisis de eficiencia de parametros por pozos: sirve para estudiar como influye el numero de pozos Poisson (2 frente a 16 o 64) en la perplejidad del modelo.
- Docencia y divulgacion: ejemplo didactico de un LM sin atencion que traduce conceptos de mecanica lagrangiana y geometria riemanniana a un modelo de lenguaje real.
- Experimentos de integracion numerica: permite probar esquemas BAOAB y relajacion de modos rigidos en un modelo de tamano manejable (repo de 0,3 GB).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad a bloque 512, asentada (media de los ultimas tres evaluaciones de 500 pasos) | 53,81 |

Resultados comparativos dentro de la escalera declarados en la model card:

| Pareja | Tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---:|---:|---:|---:|
| OpenWebText, sin pozos | 532,5M | 58,32 | 61,16 | +4,9% |
| OpenWebText, 64 pozos Poisson | 532,5M | 54,63 | 54,02 | -1,1% |
| OpenWebText, 16 pozos Poisson | 532,5M | 54,24 | 53,73 | -0,9% |
| OpenWebText, 2 pozos Poisson (este modelo) | 532,5M | 54,71 | 53,81 | -1,6% |
| Python code, sin pozos | 315M | 6,00 | 6,55 | +9,2% |
| Python code, 2 pozos Poisson | 315M | 5,71 | 5,62 | -1,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,3 GB, por lo que una copia completa de los pesos cabe con holgura en una GPU de consumo con al menos 2-4 GB de VRAM libre en precision nativa.
- GPU recomendadas: no se publican recomendaciones. Por tamano de repo, cualquier GPU de consumo (por ejemplo, RTX 3060 o RTX 4090) deberia poder cargar los pesos; las GPU de datacenter (A100, H100) solo resultarian necesarias para entrenamiento o barridos experimentales.
- Cabe en GPU de consumo: si, segun el tamano del repo (0,3 GB); no se aportan mediciones directas.
- Opciones de despliegue: PyTorch (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura no-transformer, el despliegue con esos motores no es directamente compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-PMX16) | No disponible | No disponible | 53,81 | CC BY 4.0 | Hugging Face |
| FO-b-PMX-K16 (16 pozos, primer orden) | No disponible | No disponible | 53,73 | No disponible | Hugging Face |
| PM2-PMX16 (2 pozos, segundo orden) | No disponible | No disponible | 54,71 | No disponible | Hugging Face |
| SR2 (sin pozos, segundo orden) | No disponible | No disponible | 58,32 | No disponible | Hugging Face |

La comparacion con familias de transformers del mismo tamano (por ejemplo, modelos GPT-2 o Pythia pequenos) no esta disponible en la informacion proporcionada; la unica comparacion publicada es dentro de la propia escalera SemSimula.

## Limitaciones y advertencias

- Perplejidad de 53,81 en OpenWebText, muy superior a la de transformers modernos de tamano similar; no se recomienda para uso en produccion.
- Entrenado solo en datos en ingles; no hay evidencia de capacidades multilingues.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion no evaluado; al ser un modelo de investigacion sin alineacion documentada (sin RLHF ni DPO en la informacion disponible), no hay garantias de salida fiable.
- Los resultados de benchmarks estan declarados por el autor con `verified: false`.
- La arquitectura no-transformer impide usar los motores de inferencia habituales (vLLM, llama.cpp, Ollama), lo que limita su despliegue y su integracion en pipelines estandar.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el modelo no esta pensado para ello y carece de evaluaciones de seguridad.
- No se publica la longitud de contexto maxima, la cuantizacion disponible ni el numero total de parametros, lo que dificulta su evaluacion fuera del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Coleccion "first vs second order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion "Gen 3 CFC BAOAB live gradients": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo de segundo orden (PM2-PMX16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
