# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2

## Resumen

SR2-NP (identificador `semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2`) es un modelo de lenguaje de 76,4 millones de parametros desarrollado por el autor de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo ("conservative language model") de tipo energy-based, formulado con mecanica lagrangiana y potencial escalar, con dinamica integrada mediante un integrador exacto (BAOAB) y geometria riemanniana (geodesicas con metrica de Jacobi). Es la tercera generacion ("Gen 3") de la familia y la primera rama del programa de productizacion, que elimina la "pair force" enrutada para abaratar la inferencia.

El modelo se entrena desde cero sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos x 32 x 512), sin red de score, sin enrutado top-k y sin potencial de pares: la unica via de comunicacion entre tokens son cinco canales de contexto enrutados por contenido (canales xi). Su relevancia radica en que demuestra que un nucleo conservativo sin atencion ni fuerza de pares alcanza una perplejidad de validacion de 58,51 en bloques de 512 tokens, a solo un 0,3% de la variante SR2 completa, y con un coste de entrenamiento de 0,68 s por paso en una A100 de 40 GB.

La ficha corresponde a un artefacto de investigacion pre-registrada, no a un modelo listo para produccion: la licencia es CC-BY-4.0, el unico idioma declarado es ingles y la unica metrica publicada es la perplejidad en OpenWebText.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atencion; potencial escalar con dinamica lagrangiana, integrador exacto BAOAB y geodesicas riemannianas (metrica de Jacobi) |
| Parametros totales | 76.434.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; las evaluaciones se realizan en bloques de 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (libreria `pytorch`); tamano del repositorio 0,6 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de la autoatencion de un transformer, la evolucion de las representaciones se describe como un sistema fisico con un potencial escalar y dinamica lagrangiana. Los modos rigidos se integran como osciladores amortiguados exactos mediante el integrador BAOAB, y la geometria subyacente se trata con geodesicas riemannianas bajo la metrica de Jacobi. La variante SR2-NP elimina por completo la "pair force" enrutada V_phi: no hay red de score, ni enrutado top-k, ni potencial de pares. La unica interaccion entre tokens son cinco canales de contexto enrutados por contenido (canales xi). El modelo es "fully conservative" y "attention-free".

El entrenamiento se realizo desde cero sobre OpenWebText con el mismo corpus, tokenizador, calendario y semilla que SR2, con un presupuesto de 532.480.000 tokens (32.500 pasos x 32 x 512). Se trata de un estudio de ablacion de mecanismos ("ladder study") con predicciones pre-registradas antes del entrenamiento: NP1 (perplejidad dentro del +2% de SR2) se cumplio con 58,51 (+0,33%); NP2 (dentro del +1%) tambien se cumplio; NP3 (brecha en fase estable de como maximo +0,01 nats) se cumplio con -0,0041 nats. La salud del entrenamiento fue buena: sin pasos omitidos, con la norma de gradiente global superando 1,0 en 1 de 560 pasos registrados (paso 300, 1,08, durante el warm-up). El coste fue de 0,68 s por paso en una A100 de 40 GB, con un pico de memoria de 15,1 GB en entrenamiento (19,4 GB con evaluacion).

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje con perplejidad competitiva frente a GPT-2 en el mismo presupuesto de tokens (1,175x la perplejidad de GPT-2 segun la model card).
- Arquitectura sin atencion ni transformer, lo que la hace relevante como objeto de estudio academico para mecanismos alternativos de mezcla de contexto.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Multilingue: no; solo ingles.
- Capacidad especial: nucleo conservativo con integrador exacto y canales xi enrutados por contenido, orientado a investigacion sobre mecanismos de lenguaje.

## Casos de uso

- Investigacion academica sobre arquitecturas alternativas al transformer: el modelo sirve como punto de referencia reproducible para estudiar si la mezcla de contexto sin atencion (canales xi) puede igualar a mecanismos basados en atencion con el mismo presupuesto de tokens.
- Estudios de ablacion controlados: al compartir corpus, tokenizador, calendario y semilla con SR2 y K4-R6, permite aislar el efecto de la pair force en la perplejidad final y en la dinamica de entrenamiento.
- Experimentos de modelos de lenguaje conservativos y energy-based: util para validar formulaciones lagrangianas, integradores BAOAB y geodesicas riemannianas en tareas de modelado de lenguaje.
- Reproduccion de resultados pre-registrados: las predicciones NP1-NP3 y los resultados publicados permiten verificar protocolos de ciencia pre-registrada en IA.
- Generacion de texto en ingles de baja escala para prototipado: con 76,4 millones de parametros y un checkpoint de 0,6 GB, es viable ejecutar inferencia en hardware modesto para pruebas de concepto de generacion de texto.
- Evaluacion de perplejidad como banco de pruebas: util como modelo de referencia para medir perplejidad en OpenWebText (bloques de 512 tokens) y comparar variantes de la familia SemSimula.
- Docencia y divulgacion: ejemplo practico de modelo de lenguaje no-transformer con fisica incorporada, adecuado para cursos de mecanica estadistica aplicada a aprendizaje automatico.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Pair force | Parametros | PPL asentada (OpenWebText val, bloque 512) | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| Este modelo (SR2-NP) | ninguna | 76.434.307 | 58,51 | — | 1,175x |
| SR2 (Gen 3) | entrenada con ella | 76.572.110 | 58,32 | +0,3% | 1,171x |
| K4-R6 (Gen 3, banco menor) | entrenada con ella | 64.761.802 | 59,61 | -1,8% | 1,197x |
| Rama gpt2-matched | no disponible | no disponible | 49,81 | +17,5% | 1,000x |

Notas de la model card:

- La perplejidad "asentada" es la media de las tres ultimas evaluaciones cada 500 pasos en bloque 512 (58,45; 58,54; 58,55). El mejor valor fue 56,71 en el paso 31.000 (SR2: 56,49, tambien en el paso 31.000).
- Eliminar la pair force de SR2 ya entrenado cuesta un 1,8% en 16 ventanas de validacion de 512 tokens (59,36 frente a 58,28); este modelo, entrenado sin ella, obtiene 58,41 en las mismas ventanas.
- La brecha frente a SR2 nunca supera 0,009 nats en las 65 evaluaciones compartidas; en fase estable este modelo es ligeramente mejor (-0,0035 nats de media, SD 0,0032) y ligeramente peor al final (+0,0027, SD 0,0020).
- La ganancia en la fase de decaimiento es de 0,187 nats frente a los 0,193 de SR2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 76,4 millones de parametros en precision completa (FP32) los pesos ocupan aproximadamente 0,3 GB; en FP16/BF16, unos 0,15 GB, mas el estado del integrador y los buffers de inferencia.
- GPU recomendadas: el entrenamiento se realizo en una A100 de 40 GB (pico de 15,1 GB en entrenamiento y 19,4 GB con evaluacion). Para inferencia, cualquier GPU consumer moderna (RTX 3060, RTX 4090) deberia ser suficiente dado el tamano del modelo.
- Cabe en GPU consumer: si, por el tamano del checkpoint (0,6 GB en el repositorio).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es `pytorch`, por lo que el despliegue requiere cargar los pesos directamente en PyTorch y ejecutar el integrador BAOAB.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento, 0,68 s por paso en una A100 de 40 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP (este modelo) | 76,4 M | no disponible (evaluado a 512) | 58,51 | CC-BY-4.0 | Hugging Face, PyTorch |
| SR2 (Gen 3) | 76,6 M | no disponible (evaluado a 512) | 58,32 | no disponible | Hugging Face |
| K4-R6 (Gen 3) | 64,8 M | no disponible (evaluado a 512) | 59,61 | no disponible | Hugging Face |
| gpt2-matched (SemSimula) | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

La comparativa con modelos de la misma categoria fuera de la familia SemSimula (por ejemplo, GPT-2 de 124 millones de parametros u otros modelos pequenos de lenguaje) no esta disponible en la informacion proporcionada, salvo la referencia relativa de la model card de que este modelo tiene 1,175x la perplejidad de GPT-2.

## Limitaciones y advertencias

- Es un artefacto de investigacion pre-registrada, no un modelo orientado a produccion; no se documentan garantias de robustez ni evaluaciones en tareas downstream.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion: no evaluado; no se publican metricas de fidelidad, seguridad ni sesgos.
- La unica metrica publicada es la perplejidad en OpenWebText; no hay resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo es un experimento academico y su idoneidad para produccion no esta demostrada.
- La longitud de contexto no esta declarada de forma explicita; las evaluaciones se limitan a bloques de 512 tokens.
- El despliegue requiere implementar el integrador BAOAB y la dinamica lagrangiana en PyTorch; no hay soporte documentado en frameworks de inferencia estandar.
- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Modelo SR2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo K4-R6 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Rama gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de etapa 3 (productizacion, SR2 sin pair force): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3_SR2_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
