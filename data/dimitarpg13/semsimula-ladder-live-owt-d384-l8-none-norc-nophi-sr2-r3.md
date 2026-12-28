# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-r3

## Resumen

SR2-NP-L8-R3 es un modelo de lenguaje de investigacion desarrollado por dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un "conservative language model" basado en un potencial escalar y en mecanica lagrangiana, con integracion fisica del flujo de estado y sin bloques de atencion. Tiene 76,6 millones de parametros, ocho capas y una ventana de trabajo evaluada a bloques de 512 tokens.

Esta variante concreta (denominada R3, generacion 3) reproduce la configuracion SR2-NP-L8 (ocho capas, sin fuerza de pares) cambiando unicamente el integrador: el paso de serie sustituye a la resolucion de autovalores (eigensolve) en espacio de factores de 32 dimensiones. Entrena sobre OpenWebText con exactamente 532.480.000 tokens y obtiene una perplejidad de validacion estabilizada de 49,66.

Su relevancia es metodologica: forma parte de un estudio escalonado ("ladder study") preregistrado con pares gemelos de presupuesto de tokens identico, pensado para aislar el efecto de decisiones de diseno mecanisticas. La licencia CC-BY-4.0 y el caracter de investigacion lo hacen adecuado para experimentacion academica, no para despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer: modelo de lenguaje conservativo con potencial escalar, mecanica lagrangiana, integrador exacto (CFC/BAOAB), sin bloque de atencion |
| Parametros totales | 76.594.057 (76,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado a bloques de 512 tokens; longitud maxima de contexto no disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atencion por un flujo conservativo derivado de un potencial escalar anisotropo gaussiano, con metricas riemannianas (geodesicas, metrica de Jacobi) y un espacio de Fock en su formulacion. La integracion del flujo se realiza mediante un integrador exacto del tipo CFC/BAOAB, de modo que cada capa propaga el estado a traves de un flujo cuyo componente de bajo rango se calcula con una serie de Taylor sobre el espacio de factores de 32 dimensiones en precision simple, en lugar de resolver un eigensolve (SVD de Jacobi por lotes de la matriz de Gram 32x32 en doble precision).

El entrenamiento usa OpenWebText y consume exactamente 532.480.000 tokens (32.500 pasos x 32 x 512). La ejecucion se completo en una sesion de 15,4 horas sobre una GPU RTX PRO 6000 Blackwell de 102 GB, con unos 1,7 s por paso y un pico de 42,6 GB de memoria. No se aplican fuerzas de pares (variante "no-pair-force"), y el modelo se aparea con SR2-NP-L8 bajo semilla, lotes, lotes de evaluacion y planificacion identicos, de modo que ambos constituyen gemelos que difieren solo en el integrador. Las llamadas preregistradas R3T1, R3T2 y R3T3 se confirmaron antes de leer el resultado del gemelo.

## Capacidades

- Generacion de texto en ingles mediante modelado autoregresivo de siguiente token, entrenado sobre OpenWebText.
- Razonamiento sobre secuencias de hasta 512 tokens en las evaluaciones publicadas.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- Capacidad multilingue: solo ingles.
- Capacidades especiales: integrador fisico exacto con flujo conservativo, monitor de resonancia y auditorias de fuga causales integradas en el entrenamiento (SCAF); no hay modo "thinking", vision ni audio.
- No soporta cuantizacion lista para uso (solo pesos PyTorch).

## Casos de uso

- Investigacion en arquitecturas no transformer: servir como punto de control reproducible para comparar integradores (paso de serie frente a eigensolve) bajo presupuesto de tokens identico, gracias al diseno de gemelos con semilla y planificacion compartidas.
- Ablacion mecanistica de integradores: evaluar el error de splitting de una capa frente a su flujo exacto (posicion y velocidad) y comprobar si una mejora numerica proviene de los pesos o del integrador.
- Estudio de pre-registro y reproducibilidad: usar las llamadas R3T1-R3T3 como plantilla de validacion preregistrada en experimentos de modelos de lenguaje.
- Auditoria de fuga causal en entrenamiento: reutilizar las pruebas SCAF (perturbacion futura nula, probado causales) para verificar que un modelo no filtra informacion del futuro.
- Generacion de texto academica en ingles: muestrear continuaciones de texto sobre corpus OpenWebText para analisis de perplejidad en validacion a bloque 512.
- Linea base de modelos de fisica conservativa: comparar perplejidad y salud de gradientes (norma global y estabilidad) frente a GPT-2 emparejado en parametros o en tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index; no verificados):

| Modelo | Tokens | Parametros | Perplejidad estabilizada (OpenWebText val, bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| SR2-NP-L8-R3 (este modelo), paso de serie | 0,53B | 76,6M | 49,66 | — |
| SR2-NP-L8, eigensolve | 0,53B | 76,6M | 49,27 | +0,8% |
| GPT-2 emparejado por tokens (W2), mismo plan | 0,53B | 33,7M | 48,37 | +2,7% |
| FF14, GPT-2 emparejado por parametros | 0,53B | 76,6M | 44,07 | +12,7% |

Aclaraciones: la perplejidad de 49,66 es la media de las tres ultimas evaluaciones (49,62, 49,88, 49,47); el mejor valor registrado fue 47,86 en el paso 31.000 y el final 49,47. La prediccion preregistrada R3T1 (dentro del 1% de 49,27) se cumplio con +0,79%, cerca del borde de la banda. El test de error de splitting da mejoras del 21% en posicion y del 32% en velocidad frente a SR2-NP-L8 (R3T3). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico de memoria en entrenamiento fue de 42,6 GB con un modelo de 76,6 M de parametros y pesos en precision de entrenamiento.
- GPU recomendadas: RTX PRO 6000 Blackwell (102 GB) usada por el autor en entrenamiento; para inferencia, una GPU consumer con suficiente VRAM para pesos y estado de flujo.
- Cabe en GPU consumer: si, en funcion de la precision y del estado auxiliar del integrador; no se especifica tarjeta minima.
- Opciones de despliegue: solo PyTorch (pipeline text-generation); no hay GGUF, llama.cpp, vLLM, Ollama ni TGI soportados.
- Latencia y throughput: no disponibles (el autor indica que no hay comparativa de velocidad porque los gemelos se entrenaron en tarjetas distintas; el entrenamiento registro ~1,7 s por paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto evaluado | Perplejidad (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SR2-NP-L8-R3 (este) | 76,6M | 512 | 49,66 | CC-BY-4.0 | Hugging Face, PyTorch |
| SR2-NP-L8 | 76,6M | 512 | 49,27 | CC-BY-4.0 | Hugging Face, PyTorch |
| GPT-2 emparejado por tokens (W2) | 33,7M | 512 | 48,37 | no disponible | coleccion semsimula |
| FF14 (GPT-2 emparejado por parametros) | 76,6M | 512 | 44,07 | no disponible | Hugging Face, PyTorch |

## Limitaciones y advertencias

- Un solo seed por variante: la diferencia del 0,8% frente a SR2-NP-L8 no se ha demostrado atribuible al integrador; la prediccion R3T1 cae cerca del borde de la banda.
- Sin comparativa de velocidad: los dos gemelos se entrenaron en tarjetas distintas, por lo que no se puede afirmar que el paso de serie sea mas rapido.
- Solo ingles; contexto evaluado limitado a 512 tokens.
- Modelo de investigacion con 121 descargas y 0 likes: no esta validado en produccion.
- Riesgo de alucinacion propio de un modelo entrenado solo con OpenWebText a este tamano y presupuesto de tokens; no requiere instrucciones ni ajuste por preferencias (sin RLHF/DPO mencionado).
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el proposito declarado es experimental.
- Consumo de memoria en entrenamiento elevado (42,6 GB) para su escala, derivado del estado del integrador; no apto para tarjetas de menor VRAM sin recortes.
- No hay cuantizaciones ni formatos de despliegue estandar, lo que dificulta la inferencia en entornos convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-r3
- Modelo gemelo SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- GPT-2 emparejado por parametros (FF14): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Coleccion serie paso de serie (generacion 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-series-step-no-eigensolve-6b2b1bbfecbdfadcebd0d7a3
- Coleccion generacion 3 completa (ladder 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de verificacion y costo (pre-registro): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/route3_design/06_Verification_and_Cost.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
