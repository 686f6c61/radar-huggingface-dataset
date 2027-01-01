# dimitarpg13/semsimula-ladder-live-owt-d384-l8-attention-potential-rfqk-norc-nophi-xinc-sr2

## Resumen

`dimitarpg13/semsimula-ladder-live-owt-d384-l8-attention-potential-rfqk-norc-nophi-xinc-sr2` (abreviado SR2-NP-NC-XF-L8) es un modelo de lenguaje de investigación de 77 millones de parámetros desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula, una línea experimental de modelos conservativos de lenguaje basados en mecánica lagrangiana y potenciales escalares. No es un transformer: carece de bloque de atención clásico y sustituye los canales de contexto habituales por medias móviles con decaimiento entrenable, más un campo de intercambio que actúa como una "atención conservativa" de 8 cabezas.

El modelo pertenece a la generación 3 ("Gen 3") del ladder study de SemSimula y se ha entrenado sobre OpenWebText con un presupuesto de tokens emparejado con sus modelos de referencia. Su resultado principal es una perplejidad de validación de 55,13 en el split de validación de OpenWebText (bloque 512, media de las tres últimas evaluaciones cada 500 pasos), lo que supone un 11,9 % peor que SR2-NP-L8 (49,27) y un 25,1 % peor que FF14 (44,07), un transformer de igual profundidad y ancho.

La relevancia de este modelo es exclusivamente científica: sirve para estudiar ablaciones de mecanismos en profundidad (8 capas) y comparar diseños alternativos a la atención estándar bajo condiciones controladas de datos, esquema y batches. No está pensado para uso en producción ni para despliegue comercial real.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SemSimula conservativa no transformer (sin bloque de atención clásico); integrador simpléctico BAOAB con potencial anisotrópico gaussiano, canales de contexto por media móvil y campo de intercambio (atención conservativa de 8 cabezas) |
| Parámetros totales | 76 999 569 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el autor evalúa con bloque 512 y menciona recuperación de tokens entre 17 y 256 posiciones atrás |
| Tipos de cuantización | no disponible (pesos en PyTorch; sin cuantizaciones publicadas en la información) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch); sin safetensors ni GGUF indicados en la información disponible |

## Arquitectura y entrenamiento

El modelo se encuadra en la familia SemSimula de "modelos conservativos de lenguaje": un sistema de dinámica de partículas en el que el token se trata como un estado que evoluciona bajo fuerzas derivables de un potencial escalar, integrado con el esquema BAOAB (variante de Langevin). La arquitectura tiene 8 capas, dimensión 384 y emplea un potencial gaussiano anisotrópico junto con métrica de Jacobi y geometría riemanniana en la formulación de la dinámica. Cada una de las cinco canales de contexto es una media móvil con decaimiento entrenable, sin término de contenido ("no content term"); el campo de intercambio ("exchange field") ocupa el hueco de pares y actúa como una atención conservativa: por cabeza, un softmax de query frente a key sobre tokens anteriores, cuyos valores ponderados empujan al token como fuerza dentro del paso del integrador. Con sus pesos congelados, esa fuerza es menos el gradiente de un potencial del estado del token.

Un único conjunto de mapas del campo sirve para las ocho capas, y el campo es la única lectura del modelo sobre tokens anteriores direccionada por contenido. El entrenamiento se realizó sobre OpenWebText (dataset `Skylion007/openwebtext`) con los mismos datos, esquema y batches que SR2-NP-L8, si bien el autor indica que "por la regla fijada con las llamadas previas, el modelo no está entrenado a 2B tokens". Se desconoce el número exacto de tokens, la composición del dataset y si hubo RLHF o DPO; la model card no lo indica.

## Capacidades

- Generación de texto en inglés mediante dinámica conservativa (integrador BAOAB), sin bloque transformer convencional.
- Capacidad de "recordar" y copiar tokens anteriores: en una secuencia aleatoria repetida, la segunda copia cuesta entre 4,7 y 5,6 nats (frente a 5,9–6,6 a dos capas).
- Atención conservativa por contenido a través del campo de intercambio de 8 cabezas, con una única parametrización compartida entre las 8 capas.
- Capacidad de procesar contexto mediante medias móviles con decaimiento entrenable.
- Evaluación en ventanas de validación con recuperación de tokens de 17 a 256 posiciones atrás.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Soporte multilingüe: no; solo inglés.

## Casos de uso

No se trata de un modelo orientado a aplicaciones de usuario final; todos los casos realistas son de investigación. Aun así, se listan escenarios concretos de uso:

- Estudio de ablaciones de mecanismos en profundidad: comparar a 8 capas el efecto del campo de intercambio frente a los canales con término de contenido, manteniendo datos, esquema y presupuesto de tokens constantes.
- Investigación en arquitecturas alternativas a la atención: evaluar la viabilidad de la "atención conservativa" como sustituto parcial de la auto-atención estándar en modelos pequeños de 77 M de parámetros.
- Reproducción científica: el modelo está pre-registrado y permite reproducir el ladder study de SemSimula con el mismo pipeline, dataset y número de pasos (32 500+ pasos).
- Análisis de copia y recuperación de contexto largo: medir el coste en nats de recuperar tokens a distintas distancias (17–256 posiciones) para caracterizar el comportamiento de los canales de media móvil sin término de contenido.
- Evaluación de integradores físicos en ML: probar la estabilidad del esquema BAOAB y la sensibilidad al tamaño de paso del integrador (el modelo pierde menos que SR2-NP-L8 al refinar los pasos de capa).
- Investigación sobre geometría riemanniana y métrica de Jacobi aplicadas al modelado de secuencias: base experimental para validar el uso de potenciales anisotrópicos gaussianos en la dinámica del token.

## Benchmarks y rendimiento

Los datos son los declarados por el autor en el model-index y en la model card (ninguno está verificado de forma independiente).

| Modelo | Canales de contexto | Hueco de pares | Parámetros | PPL (OpenWebText val, bloque 512) | Diferencia vs. este modelo |
|---|---|---:|---:|---:|---:|
| **Este modelo (SR2-NP-NC-XF-L8)** | Medias móviles, sin término de contenido | Campo de intercambio, atención conservativa 8 cabezas | 76 999 569 | **55,13** | — |
| SR2-NP-L8 | Con término de contenido | Vacío | 76 594 057 | 49,27 | +11,9 % |
| SR2-NP-NC-XF (2 capas) | Medias móviles, sin término de contenido | Campo de intercambio, 8 cabezas | 76 839 819 | 58,78 | −6,2 % |
| SR2-NP (2 capas) | Con término de contenido | Vacío | 76 434 307 | 58,51 | −5,8 % |
| FF14 (transformer, misma profundidad, ancho y parámetros) | — | — | no disponible | 44,07 | +25,1 % |
| GPT-2 emparejado W2 (transformer, misma profundidad y ancho) | — | — | 33,7 M | 48,37 | +14,0 % |

El valor "settled" de 55,13 es la media de las tres últimas evaluaciones (55,18; 55,22; 54,99) en los pasos 31 500, 32 000 y 32 500. El mejor checkpoint reportado es 53,30 (paso no indicado). Otros datos relevantes mencionados en la model card:

- Apagar el campo de intercambio en las ocho capas cuesta 0,75 nats por token; apagarlo en una sola capa cuesta como máximo 0,09 nats.
- Frente a SR2-NP-L8, en las mismas ventanas de validación el modelo va 0,13 nats por token por detrás cuando se recupera un token de 17 a 256 posiciones atrás y 0,15 cuando no se recupera nada.
- La brecha entre diseños se abre con learning rate constante: alcanza 0,136 nats en el paso 21 500.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 76 999 569 parámetros en PyTorch y pesos sin cuantificar publicados, se puede estimar del orden de 0,3 GB en fp32/bf16 teniendo en cuenta el tamaño del repositorio (0,3 GB). No obstante, el autor no publica cifras de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) debería poder cargar los pesos por tamaño; no hay especificación oficial por parte del autor.
- Cabe en GPU consumer: sí, por tamaño de pesos (77 M de parámetros), sin cifras oficiales de consumo.
- Opciones de despliegue: no se indican soportes específicos (vLLM, llama.cpp, Ollama, TGI). La librería declarada es PyTorch y la arquitectura no es un transformer estándar, por lo que las herramientas habituales de despliegue probablemente no lo soporten sin código específico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | PPL OpenWebText val (bloque 512) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| **Este modelo (SR2-NP-NC-XF-L8)** | SemSimula conservativo, 8 capas, atención conservativa | 76 999 569 | no disponible (evaluado a 512) | 55,13 | CC BY 4.0 | Hugging Face, 0 descargas en la información |
| SR2-NP-L8 | SemSimula conservativo, 8 capas, canales con término de contenido | 76 594 057 | no disponible | 49,27 | no disponible en la información | Hugging Face (enlazado por el autor) |
| SR2-NP-NC-XF (2 capas) | SemSimula conservativo, 2 capas, atención conservativa | 76 839 819 | no disponible | 58,78 | no disponible en la información | Hugging Face (enlazado por el autor) |
| FF14 | Transformer, misma profundidad y ancho | no disponible | no disponible | 44,07 | no disponible en la información | Hugging Face (enlazado por el autor) |
| GPT-2 emparejado W2 | Transformer | 33,7 M | no disponible | 48,37 | no disponible en la información | Hugging Face (enlazado por el autor) |

La comparativa es interna a la línea SemSimula del mismo autor; no hay comparables externos documentados en la información disponible.

## Limitaciones y advertencias

- Un único seed: el autor advierte explícitamente que no se ha reproducido con múltiples semillas.
- Dos mecanismos diferencian esta variante de SR2-NP-L8 (canales sin término de contenido y campo de intercambio), por lo que la brecha de rendimiento no permite atribuirla a uno solo de ellos.
- Las ablaciones a inferencia miden cuánto depende el modelo entrenado de un mecanismo, no lo que habría logrado entrenar sin él.
- El modelo "no está entrenado a 2B tokens" según la regla fijada con las llamadas previas; el presupuesto de entrenamiento puede no ser el ideal.
- Rendimiento inferior a SR2-NP-L8 (55,13 frente a 49,27) y a todos los transformers comparados en la tabla (44,07 de FF14; 48,37 del GPT-2 emparejado).
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: no cuantificado en la información; sin embargo, por ser un modelo de investigación de 77 M de parámetros, la capacidad generativa real será muy limitada.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el modelo es experimental (tags "research", "mechanism-ablation", "ladder-study"), no validado para producción.
- No es un transformer ni tiene atención estándar; puede no ser compatible con herramientas estándar de despliegue (vLLM, llama.cpp, Ollama, TGI) sin código específico.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K u otros): solo perplejidad en OpenWebText.
- Cero descargas y cero likes en la información de Hugging Face: ecosistema mínimo para soporte o mantenimiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-attention-potential-rfqk-norc-nophi-xinc-sr2
- SR2-NP-L8 (8 capas, canales con término de contenido, 49,27 PPL): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP-NC-XF, 2 capas (58,78 PPL): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2
- SR2-NP, 2 capas (58,51 PPL): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NC, 2 capas (canales sin término de contenido): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- FF14 (transformer emparejado, 44,07 PPL): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 emparejado W2 (48,37 PPL): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Colección "Gen 3: canales sin término de contenido": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
