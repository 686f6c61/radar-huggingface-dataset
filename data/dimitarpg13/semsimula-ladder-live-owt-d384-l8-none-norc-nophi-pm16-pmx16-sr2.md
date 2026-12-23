# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2` es un modelo de lenguaje experimental de 76,6 millones de parámetros desarrollado por el usuario de Hugging Face `dimitarpg13`, dentro de su línea de investigación "semsimula" sobre modelos de lenguaje conservativos basados en mecánica lagrangiana. No es un transformer: carece de bloques de atención y se construye como un sistema dinámico con potencial escalar, integrador exacto y geometría riemanniana, entrenado sobre OpenWebText.

El modelo pertenece a la "generación 3" del estudio escalera (ladder study) del autor y combina el núcleo conservativo de ocho capas SR2-NP-L8 con 16 "pozos" de modo Poisson (PMX-K16-NP) integrados de forma exacta en el flujo amortiguado. La comparación emparejada por paso muestra que, con 532,48 millones de tokens de entrenamiento, alcanza una perplejidad de validación de 48,55 en bloques de 512 tokens, un 1,46 % mejor que su variante sin pozos (SR2-NP-L8, 49,27).

Su relevancia es fundamentalmente investigadora: documenta de forma pre-registrada y con gradientes en vivo cómo distintas decisiones de arquitectura no-transformer (profundidad, pozos de potencial, fuerza de pares enrutada) afectan a la perplejidad bajo presupuestos de cómputo idénticos. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloques de atencion; modelo de lenguaje conservativo con potencial escalar gaussiano anisotropo, mecanica lagrangiana, integrador exacto (BAOAB/CfC), geometria riemanniana (metricas de Jacobi), 16 pozos de modo Poisson |
| Parametros totales | 76.600.361 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los benchmarks se evaluan en bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (libreria PyTorch; tamano del repo 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un sistema dinamico de segundo orden sin atencion: cada capa se describe mediante un potencial escalar gaussiano anisotropo y una metrica riemanniana (metrica de Jacobi), integrado con un esquema BAOAB exacto para el flujo amortiguado de modos rigidos. Sobre el nucleo SR2-NP-L8 (ocho capas, sin fuerza de pares enrutada) se anaden 16 pozos de modo Poisson cuyos centros (6.144 parametros), profundidades por modo y capa (128) y anchuras y semividas por modo (32) suman 6.304 parametros adicionales respecto a la variante sin pozos. Los modos se comparten entre capas; solo sus profundidades se ajustan por capa.

El entrenamiento usa OpenWebText como unico corpus, con un presupuesto de 532.480.000 tokens (32.500 pasos x 32 x 512), tokenizador y lotes de validacion identicos a los del resto de la escalera, y semilla, horario y tasa de aprendizaje compartidos para permitir comparacion emparejada por paso. No se menciona RLHF ni DPO. El autor reporta salud de entrenamiento: ningun paso omitido, ningun disparo de watchdog o de picos, norma global de gradiente superior a 1,0 en 4 de 662 pasos registrados (maximo 1,81 en el paso 18.800, recuperado de inmediato) y dos reanudaciones con estado de optimizador y muestreador de lotes restaurados.

## Capacidades

- Generacion de texto autoregresiva en ingles, evaluada mediante perplejidad en OpenWebText.
- Modelado de lenguaje a nivel de investigacion: el modelo esta disenado para medir el efecto de decisiones arquitectonicas, no para tareas de usuario final.
- Razonamiento, codigo, matematicas, vision y audio: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Estudio de ablaciones controladas: el modelo sirve como punto de comparacion emparejado por paso frente a SR2-NP-L8, PMX-K16-NP y SR2-NP para aislar el efecto de los pozos de modo Poisson y de la profundidad bajo un presupuesto de tokens identico.
- Investigacion en modelos de lenguaje no transformer: permite reproducir y auditar una arquitectura lagrangiana conservativa sin atencion, con integrador exacto y geometria riemanniana, como alternativa experimental a los transformers.
- Validacion de tecnicas de integracion numerica: el uso de BAOAB y de flujo amortiguado de modos rigidos exacto es un caso de estudio para quienes trabajan en integradores simpledicos y modelos basados en energia.
- Reproducibilidad de estudios pre-registrados: el modelo forma parte de una escalera con semilla, horario y lotes compartidos, util para verificar resultados de perplejidad en OpenWebText bajo condiciones controladas.
- Analisis de dinamica de entrenamiento: las curvas por paso publicadas (ventaja inicial de los pozos que se pierde hacia el paso 3.500, y ventaja ligera al final de la fase estable) permiten estudiar cuando una innovacion arquitectonica deja de aportar.
- Docencia y formacion: como ejemplo didactico de modelo de lenguaje de ~76 M de parametros entrenado desde cero sobre OpenWebText, con metricas y curvas de entrenamiento detalladas y trazables.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros):

| Modelo | Capas | Pozos | Parametros | PPL asentada (bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|---:|
| Este modelo (L8-PMX-K16-NP) | 8 | 16 | 76.600.361 | 48,55 | - |
| SR2-NP-L8 | 8 | 0 | 76.594.057 | 49,27 | -1,46 % |
| PMX-K16-NP | 2 | 16 | 76.440.514 | 54,21 | -10,44 % |
| SR2-NP | 2 | 0 | 76.434.307 | 58,51 | -17,02 % |
| GPT-2 FF14 emparejado (misma anchura, profundidad y parametros) | 8 | - | 76.614.144 | 44,07 | +10,17 % |
| GPT-2 W2 emparejado (horario y tasa de aprendizaje de la escalera) | 8 | - | 33.691.776 | 48,37 | +0,37 % |
| Brazo gpt2-matched (horario coseno propio a 6e-4) | 8 | - | 33.691.776 | 49,81 | -2,53 % |

Notas del autor: la perplejidad asentada es la media de las tres ultimas evaluaciones (48,57; 48,69; 48,39); el mejor valor fue 46,75 en el paso 31.000, con una caida equivalente en SR2-NP-L8 en el mismo paso (47,43) sobre los mismos lotes. El modelo ve exactamente 532.480.000 tokens de entrenamiento.

Comparacion por pasos frente a SR2-NP-L8: 494,87 frente a 501,33 en el paso 500; 182,47 frente a 193,10 en el 1.500; 112,16 frente a 112,99 en el 3.500; 94,78 frente a 94,44 en el 5.000; 70,33 frente a 70,30 en el 10.000; 57,57 frente a 58,76 en el 20.000; 54,24 frente a 55,06 en el 25.000; 48,52 frente a 49,34 en el 30.000. La ventaja de los pozos es del 7,35 % con dos capas y del 1,46 % con ocho; la profundidad reduce la perplejidad un 15,8 % sin pozos y un 10,4 % con ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 76,6 M de parametros, en fp32 serian aproximadamente 0,31 GB de pesos (mas estados y buffers del integrador), y en fp16/bf16 unos 0,15 GB. El repositorio ocupa 1,2 GB, lo que sugiere que puede contener checkpoints o estados adicionales.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) deberia ser suficiente.
- Cabe en GPU consumer: si, por el numero de parametros, aunque no hay datos publicados de despliegue.
- Opciones de despliegue: no disponibles. Al ser una arquitectura no transformer implementada en PyTorch, no se puede asumir compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (L8-PMX-K16-NP) | 76,6 M | No disponible | 48,55 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SR2-NP-L8 | 76,59 M | No disponible | 49,27 | No disponible en la informacion | Hugging Face (dimitarpg13) |
| PMX-K16-NP (2 capas) | 76,44 M | No disponible | 54,21 | No disponible en la informacion | Hugging Face (dimitarpg13) |
| GPT-2 FF14 emparejado | 76,61 M | No disponible | 44,07 | No disponible en la informacion | Hugging Face (dimitarpg13) |
| GPT-2 W2 emparejado | 33,69 M | No disponible | 48,37 | No disponible en la informacion | Hugging Face (dimitarpg13) |

El GPT-2 FF14 emparejado, con la misma anchura, profundidad y numero de parametros, obtiene una perplejidad un 10,17 % mejor, por lo que la arquitectura conservativa no supera al transformer de referencia en este presupuesto de entrenamiento.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas de usuario final; la model card lo enmarca en un estudio de ablacion pre-registrado.
- Solo ingles: la etiqueta de idioma es `en` y el corpus de entrenamiento es OpenWebText.
- Riesgo de alucinacion: no evaluado; con 76,6 M de parametros y 532 M de tokens de entrenamiento, la calidad de generacion sera limitada.
- Sesgos conocidos: no documentados; OpenWebText hereda los sesgos de contenido web en ingles.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el autor no ofrece garantias ni soporte.
- Resultados no verificados: la metrica de perplejidad figura con `verified: false` en el model-index.
- Despliegue incierto: al no ser un transformer, las herramientas estandar de inferencia (vLLM, llama.cpp, TGI) probablemente no sean compatibles; no hay documentacion de despliegue.
- Longitud de contexto no documentada: las evaluaciones usan bloques de 512 tokens, pero no se especifica la ventana maxima soportada.
- Dependencia de codigo propio: requiere el codigo del autor para cargar e integrar el modelo, no incluido en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- PMX-K16-NP (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
