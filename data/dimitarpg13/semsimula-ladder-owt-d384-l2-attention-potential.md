# dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential

## Resumen

semsimula-ladder-owt-d384-l2-attention-potential es un modelo de lenguaje experimental desarrollado por el autor dimitarpg13 dentro de la coleccion SemSimula, una escalera de ablacion de mecanismos sobre OpenWebText con d=384 y L=2. Se trata de un modelo no transformer y sin atencion clasica (attention-free), de tipo Fock-PARFLM, en el que el campo de intercambio se introduce como potencial escalar conservativo en lugar de como atencion no conservativa. Forma parte de la Generacion 2 de la escalera, una generacion ya superada que se conserva como control emparejado.

El modelo resuelve, en el marco de la investigacion del autor, la pregunta de que aporta cada mecanismo de la arquitectura Fock-PARFLM: el brazo "attention_potential" elimina la parte no conservativa del campo de intercambio, manteniendo activo el canal inverso. Todos los brazos de la escalera vieron exactamente 532.480.000 tokens de entrenamiento (32.500 pasos x 32 x 512) sobre el mismo corpus, tokenizador y lotes de validacion, de modo que las diferencias de perplejidad aislan mecanismos y no presupuestos de computo.

Su relevancia es principalmente metodologica: documenta una investigacion pre-registrada sobre modelos conservativos basados en energia y mecanica lagrangiana, e incluye una correccion publica importante (la "hambruna de gradientes" por fuentes desacopladas) que invalida las lecturas originales del coste de la conservatividad. No es un modelo destinado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no transformer, attention-free), con campo de intercambio como potencial escalar conservativo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 0.6 GB |

## Arquitectura y entrenamiento

La arquitectura es un Fock-PARFLM: un modelo de lenguaje no transformer y sin atencion, construido sobre un formalismo de espacio de Fock con registros virtuales, un campo de intercambio y un canal inverso (reverse channel). El modelo se enmarca en la familia de modelos conservativos basados en energia y mecanica lagrangiana, con un potencial escalar V-phi y una variable xi. En este brazo concreto, el campo de intercambio (la atencion enrutada por xi) entra como potencial escalar, de forma que su fuerza es un gradiente; el canal inverso sigue activo y no es el gradiente de nada, por lo que el modelo en su conjunto permanece no conservativo.

El entrenamiento se realizo sobre OpenWebText (Skylion007/openwebtext) con 532.480.000 tokens exactos por brazo (32.500 pasos x 32 x 512), mismo corpus, tokenizador y lotes de validacion para todos los brazos de la escalera. Un caveat tecnico central: en toda la Generacion 2 las fuentes de V-phi y xi se entrenaron desacopladas (detached), lo que mantiene causal cada fuerza pero impide que el gradiente de la perdida llegue a tokens anteriores por esos canales. El autor documenta que reentrenar con gradientes vivos cambia sustancialmente los resultados: este brazo pasa de 80,90 a 61,11 con la sonda de ruta de gradiente y a 54,21 con todas las rutas vivas. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles (pipeline text-generation).
- Modelo de investigacion para ablacion de mecanismos: permite comparar arquitecturas que difieren en exactamente un mecanismo.
- Mecanismo Fock con registros virtuales y canal inverso.
- Campo de intercambio configurado como potencial escalar conservativo (fuerza como gradiente).
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente documentadas.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Investigacion academica sobre modelos conservativos: sirve como control emparejado para medir el efecto de convertir un campo de intercambio en potencial escalar, comparando directamente contra el brazo "attention" (63,51 PPL) y el brazo "no-exchange" (66,98 PPL).
- Reproduccion de estudios pre-registrados: el modelo permite verificar predicciones registradas antes de la ejecucion sobre el ordenamiento de perplejidades entre brazos.
- Analisis de rutas de gradiente: util para estudiar el fenomeno de "hambruna de gradientes" documentado por el autor, comparando la convencion detached frente a gradientes vivos.
- Docencia sobre arquitecturas no transformer: ejemplo concreto de modelo basado en energia y mecanica lagrangiana, sin atencion, con registros virtuales.
- Ablacion de conservatividad en modelos de lenguaje: permite aislar el coste (o no) de imponer estructura conservativa en una componente concreta.
- Referencia metodologica para diseno experimental: ilustra un protocolo de presupuesto de tokens igualado (532,48 M tokens) y evaluacion con lotes de validacion compartidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), medidos sobre OpenWebText, split de validacion, perplejidad en bloque de 512, media de las tres ultimas evaluaciones de 500 pasos en bloque 512:

| Modelo | Mecanismo eliminado | PPL asentada | vs GPT-2 |
|---|---|---|---|
| GPT-2 emparejado (baseline) | arquitectura de referencia | 49,81 | 1,000x |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275x |
| Fock-PARFLM, campo de intercambio como potencial (este modelo) | parte no conservativa del campo de intercambio | 80,90 | 1,624x |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345x |
| Control solo conservativo (Fock desactivado) | el mecanismo Fock (ruta registro-a-token) | 87,93 | 1,765x |

Diferencias medidas entre brazos:

| Comparacion | Valor |
|---|---|
| GPT-2 emparejado a campo de intercambio activo | 49,81 a 63,51: +13,70 PPL (+27,5%) |
| Campo de intercambio activo a potencial | 63,51 a 80,90: +17,39 PPL (+27,4%) |
| Campo de intercambio activo a sin campo | 63,51 a 66,98: +3,47 PPL (+5,5%) |
| Sin campo a campo como potencial | 66,98 a 80,90: +13,92 PPL (+20,8%) |

Advertencia del autor: estas perplejidades son mediciones correctas de la convencion con fuentes desacopladas, pero las lecturas de las diferencias como "precio del mecanismo Fock" o "precio de la conservatividad" quedan retiradas. Con gradientes vivos, este brazo baja a 61,11 (sonda de ruta de gradiente) y a 54,21 (todas las rutas vivas); el brazo sin intercambio baja de 66,98 a 53,12; el control solo conservativo baja de 87,93 a 57,76.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,6 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma oficial; por el tamano del repositorio es plausible en tarjetas con 4-8 GB de VRAM, pero no hay confirmacion del autor.
- Opciones de despliegue: no disponible (libreria pytorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Comparacion con los otros brazos de la misma escalera (mismo corpus, tokenizador, presupuesto de tokens y validacion):

| Modelo | Mecanismo | PPL (OpenWebText val, bloque 512) | Licencia |
|---|---|---|---|
| GPT-2 emparejado | transformer de referencia | 49,81 | no disponible en esta ficha |
| Fock-PARFLM, campo de intercambio activo | campo de intercambio no conservativo | 63,51 | CC-BY-4.0 |
| Fock-PARFLM, campo como potencial (este modelo) | campo conservativo + canal inverso | 80,90 | CC-BY-4.0 |
| Fock-PARFLM, sin campo de intercambio | sin campo de intercambio | 66,98 | CC-BY-4.0 |
| Control solo conservativo | Fock desactivado | 87,93 | CC-BY-4.0 |

Alternativas externas de la misma categoria (modelos no transformer o energy-based de investigacion): no disponible.

## Limitaciones y advertencias

- Generacion superada: el autor marca explicitamente este modelo como "Generation 2 of 3: superseded", conservado solo como control emparejado.
- Convencion de fuentes desacopladas (detached) en V-phi y xi: el gradiente de la perdida nunca llega a tokens anteriores por esos canales, lo que degrada el rendimiento y motiva la retirada de las lecturas causales originales.
- Perplejidad elevada (80,90) frente al baseline transformer emparejado (49,81), incluso dentro de la convencion detached.
- Solo ingles.
- Capacidades de generacion limitadas: sin tool calling, sin agentes, sin razonamiento multi-paso documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo es de investigacion y no se documenta su idoneidad para produccion.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor.
- Longitud de contexto no especificada; las evaluaciones se realizan con bloque de 512.
- Resultados de benchmarks marcados como no verificados (`verified: false`).
- No se proporcionan instrucciones de despliegue ni formatos cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo emparejado con gradientes vivos (sonda de ruta de gradiente): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo con todas las rutas vivas: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo sin campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo sin campo de intercambio con rutas vivas: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo solo conservativo con rutas vivas: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo con campo de intercambio activo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Generacion 3 (modelos actuales): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre la investigacion de hambruna de gradientes: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
