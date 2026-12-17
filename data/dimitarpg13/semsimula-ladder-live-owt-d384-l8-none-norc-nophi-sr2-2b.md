# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b` (abreviado SR2-NP-L8-2B) es un modelo de lenguaje experimental de 76,6 millones de parametros desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, con integracion exacta mediante el integrador BAOAB y geometria riemanniana (metricas de Jacobi), sin atencion ni capas de atencion clasicas. El modelo tiene ocho capas de profundidad y fue entrenado sobre OpenWebText durante 130.000 pasos, lo que equivale a 2,13 mil millones de tokens.

Su relevancia es fundamentalmente de investigacion: forma parte de un estudio escalonado (ladder study) pre-registrado que compara de forma controlada una arquitectura fisica no-transformer frente a referencias GPT-2 emparejadas en tokens, profundidad y presupuesto de computo. En esa comparacion, este modelo alcanza una perplejidad de validacion de 38,90 (bloque 512), un 8,9% por debajo del GPT-2 emparejado de 33,7 millones de parametros (42,69) y un 21,0% por debajo de su propia version entrenada con 0,53B de tokens (49,27). El modelo esta liberado bajo licencia CC-BY-4.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (energy-based, potencial escalar, mecanica lagrangiana, integrador BAOAB, metricas de Jacobi); no transformer y sin atencion |
| Parametros totales | 76.594.057 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque 512 en validacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; tamano del repo 1,2 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generacion 3 de la familia SemSimula y se describe como un modelo de lenguaje conservativo ("fully-conservative", "attention-free", "non-transformer"). En lugar de la pila de atencion habitual, emplea un potencial escalar anisotropo gaussiano con espacio de Fock, sin fuerza de pares ("no-pair-force", "none"), integrado de forma exacta con el esquema BAOAB y una formulacion de cfc. La geometria del espacio latente se trata mediante geodesicas riemannianas con la metrica de Jacobi. Los 76,6 millones de parametros se comparten a lo largo de la profundidad: el potencial, los canales de contexto y los embeddings son comunes, y las ocho capas solo difieren en sus codigos de profundidad y compuertas de registro (register gates), que no tienen ruta hacia los tokens cuando el canal inverso esta desactivado.

El entrenamiento se realizo sobre OpenWebText (split de validacion propio de la escalera de modelos) durante 130.000 pasos con un tamano de lote de 32 y bloques de 512 tokens, lo que suma exactamente 2.129.920.000 tokens (unos 28 tokens por parametro, frente a unos 63 del GPT-2 emparejado a 2B). Se ejecuto en cinco sesiones de Colab (cuatro en A100 80 GB y una en G4), reanudando desde el autosave con el estado del optimizador y el muestreador de lotes restaurados. Hubo un paso omitido (59.034) por un gradiente no finito debido a un underflow en la lectura de registros, sin ruta hacia los tokens en este modelo. Se realizaron 26 auditorias de fuga en entrenamiento (SCAF), de las cuales 25 fueron limpias y una se atribuyo a redondeo en TF32; a partir del paso 90.000 se desactivo TF32 y las nueve auditorias restantes fueron limpias.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con evaluacion de perplejidad en bloques de 512 tokens.
- Arquitectura sin atencion (attention-free) y no transformer, orientada a la investigacion de mecanismos alternativos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.
- Uso principal como objeto de estudio de ablacion de mecanismos (mechanism-ablation) y estudio escalonado pre-registrado.

## Casos de uso

- Investigacion academica en arquitecturas alternativas al transformer: el modelo sirve como punto de comparacion controlado frente a GPT-2 emparejados en tokens y profundidad, gracias a que comparte presupuesto de entrenamiento y esquema de tasa de aprendizaje con las referencias de la escalera.
- Estudios de modelos de lenguaje basados en energia: permite analizar si un potencial escalar conservativo con integrador BAOAB puede igualar o superar a la atencion en modelado de lenguaje a escala de decenas de millones de parametros.
- Experimentos de ablacion de mecanismos: las etiquetas "mechanism-ablation" y "ladder-study" indican que el modelo esta disenado para aislar el efecto de componentes (fuerza de pares, profundidad, canales de contexto) manteniendo el resto constante.
- Validacion de tecnicas de integracion numerica: el uso de BAOAB y metricas de Jacobi lo hace adecuado para probar integradores exactos y formulaciones riemannianas en modelos generativos.
- Reproducibilidad de entrenamiento a bajo coste: al caber en una A100 80 GB y haberse entrenado en sesiones de Colab, sirve como referencia reproducible para laboratorios con recursos limitados.
- Analisis de perplejidad en OpenWebText: util como linea base para comparar perplejidad en el split de validacion de OpenWebText a bloque 512 frente a otros modelos de la misma escalera.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Tokens | Parametros | Perplejidad (settled) | Relacion con este modelo |
|---|---:|---:|---:|---:|
| SR2-NP-L8-2B (este modelo) | 2,13B | 76,6M | 38,90 | — |
| SR2-NP-L8 (mismo modelo a 0,53B) | 0,53B | 76,6M | 49,27 | -21,0% |
| SR2-2B (dos capas con fuerza de pares) | 2,13B | 76,6M | 48,58 | -19,9% |
| GPT-2 emparejado a 2B (G2B, ocho capas) | 2,13B | 33,7M | 42,69 | -8,9% |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 33,7M | 48,37 | -19,6% |
| FF14 (GPT-2 emparejado en parametros, 0,53B) | 0,53B | 76,6M | 44,07 | -11,7% |

Metrica: perplejidad de validacion en bloque 512 sobre el archivo de validacion de OpenWebText de la escalera; "settled" es la media de las tres ultimas evaluaciones (38,81, 39,36 y 38,53). Mejor valor 37,91 en el paso 126.500; valor final 38,53. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 76,6 millones de parametros y pesos en PyTorch (repo de 1,2 GB), la inferencia en precision completa cabe holgadamente en una GPU consumer de 8-16 GB.
- GPU recomendadas: el autor uso A100 80 GB y una G4 para el entrenamiento; para inferencia no se especifican requisitos.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (76,6M de parametros), aunque no se documentan pruebas concretas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-2B (este modelo) | 76,6M | No disponible | 38,90 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado a 2B (G2B) | 33,7M | No disponible | 42,69 | No disponible | Hugging Face (dimitarpg13) |
| FF14 (GPT-2 emparejado en parametros, 0,53B) | 76,6M | No disponible | 44,07 | No disponible | Hugging Face (dimitarpg13) |
| SR2-2B (dos capas con fuerza de pares) | 76,6M | No disponible | 48,58 | No disponible | Hugging Face (dimitarpg13) |

La comparacion directa con modelos de proposito general (GPT-2 estandar, Pythia, etc.) no esta disponible en la informacion proporcionada; las referencias son los modelos emparejados de la propia escalera del autor.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion ni para tareas de proposito general.
- Solo ingles; sin soporte multilingue.
- Arquitectura no transformer y sin atencion: puede presentar comportamientos y limitaciones no caracterizadas frente a modelos estandar.
- Riesgo de alucinacion: no evaluado ni documentado; al ser un modelo pequeno (76,6M de parametros) entrenado con 2,13B de tokens, la calidad de generacion es limitada.
- La comparacion de paridad a igual numero de parametros no esta cerrada: el GPT-2 emparejado en parametros (FF14) solo tiene ejecucion a 0,53B tokens, segun indica el propio autor.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no ofrece garantias de calidad para aplicaciones productivas.
- El benchmark de perplejidad no esta verificado (`verified: false`) y procede del propio autor.
- Se documento un paso omitido por gradiente no finito y una auditoria de fuga con veredicto LEAK atribuida a redondeo en TF32; aunque el autor indica que no afecta a los logits, conviene tenerlo en cuenta al reproducir.
- Longitud de contexto no documentada; la evaluacion se limita a bloques de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Version a 0,53B tokens (SR2-NP-L8): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-2B (dos capas con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- FF14 (GPT-2 emparejado en parametros): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Coleccion 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
