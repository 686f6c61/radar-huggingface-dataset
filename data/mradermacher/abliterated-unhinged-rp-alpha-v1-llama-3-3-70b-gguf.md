# mradermacher/Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B-GGUF

## Resumen

Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B-GGUF es la version cuantizada en formato GGUF que el usuario mradermacher publica del modelo fusionado Darkhn-Graveyard/Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B. Se trata de un merge de modelos basado en la arquitectura Llama 3.3 70B, orientado a generacion conversacional y roleplay (RP) sin las capas habituales de rechazo o censura ("abliterated"), y distribuido en una amplia coleccion de cuantizaciones estaticas K-quants y IQ-quants para su uso local.

El modelo cuenta con 70.553.706.560 parametros (aproximadamente 70,5 mil millones) en pesos completos y esta etiquetado unicamente para ingles. El repositorio contiene 12 variantes GGUF que van desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB en dos particiones), lo que permite desplegar un modelo de 70B en hardware de consumo con memoria suficiente, aunque con las limitaciones de calidad propias de las cuantizaciones bajas.

Su relevancia actual radica en ser un punto de entrada practico para experimentar con modelos fusionados de gran tamano sin censura en entornos locales mediante llama.cpp, Ollama o herramientas compatibles con GGUF. No obstante, al no existir model card detallada del modelo base ni datos de benchmarks, su evaluacion debe hacerse empiricamente antes de cualquier uso en produccion. La licencia no esta declarada en el Hub, lo que constituye un riesgo legal para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Llama 3.3 70B (modelo fusionado / merge) |
| Parametros totales | 70.553.706.560 (aprox. 70,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo deriva de Darkhn-Graveyard/Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B, un modelo fusionado mediante la herramienta mergekit (etiquetado como "merge" y "mergekit" en los metadatos). La arquitectura subyacente corresponde a Llama 3.3 70B, un transformer denso de 70,5 mil millones de parametros, sobre el que se han aplicado tecnicas de abliteration (ablacion de las direcciones de activacion asociadas a rechazos) y ajuste orientado a roleplay.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO u otros metodos de alineacion aplicados al merge, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Este repositorio concreto unicamente contiene las cuantizaciones GGUF generadas por mradermacher a partir del modelo base, sin detalles adicionales sobre el proceso de fusion.

## Capacidades

- Generacion de texto conversacional en ingles, orientado a roleplay y dialogo abierto.
- Generacion creativa y narrativa, con menor restriccion de contenido fruto de la abliteration.
- Conversacion multi-turno.
- Capacidades de razonamiento, codigo y matematicas: no disponibles de forma declarada; dependen del modelo Llama 3.3 subyacente y no estan verificadas en esta model card.
- Soporte de tool calling / function calling: no disponible de forma declarada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma declarada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking / etiquetas think: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Roleplay y narrativa interactiva local: el modelo esta especificamente fusionado y abliterado para conversaciones de rol sin filtros, lo que lo hace adecuado para prototipos de personajes y chatbots narrativos ejecutados en local con llama.cpp u Ollama.
- Experimentacion con modelos sin censura: util para investigadores que quieren estudiar el comportamiento de modelos abliterados de 70B frente a sus versiones alineadas, comparando tasas de rechazo y calidad de respuesta.
- Evaluacion de cuantizaciones en hardware de consumo: las 12 variantes GGUF permiten reproducir experimentos de degradacion de calidad por cuantizacion (Q2_K frente a Q8_0) en un mismo modelo de 70B.
- Entornos aislados sin API externa: al poder ejecutarse en local, encaja en escenarios de privacidad donde el contenido conversacional no debe salir de la maquina.
- Base para nuevos merges: el modelo base puede servir como componente en pipelines de mergekit para crear variantes especializadas de Llama 3.3 70B.
- Generacion creativa de ficcion y guiones: la ausencia de moderacion agresiva permite explorar generos y tematicas que otros modelos filtran, siempre que el operador asuma la responsabilidad sobre el contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y archivo GGUF publicado):
  - Q2_K: 26,5 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: entre 31,0 y 37,2 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: entre 38,4 y 42,6 GB.
  - Q5_K_S / Q5_K_M: entre 48,8 y 50,0 GB.
  - Q6_K: 58,0 GB.
  - Q8_0: 75,1 GB.
  - A estas cifras hay que sumar memoria adicional para el contexto KV-cache y overhead del runtime.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x RTX 3090/4090 con NVLink o descarga por capas) para las cuantizaciones de mayor calidad; una sola GPU de 24 GB puede ejecutar Q2_K/Q3_K con descarga parcial a RAM.
- Cabe en GPU de consumo: si, en configuraciones con al menos 24 GB de VRAM (RTX 3090, RTX 4090) para cuantizaciones bajas (Q2_K, Q3_K_S), aceptando degradacion de calidad; para Q4 y superiores se recomienda 48 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien es posible usar vLLM/TGI cargando el modelo base en formato Hugging Face, aunque este repositorio solo distribuye GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B-GGUF (este) | 70,5 B | no disponible | sin benchmarks publicados | no disponible | GGUF en Hugging Face |
| Llama 3.3 70B instruct (modelo de referencia de Meta) | 70 B | no disponible en esta ficha | ampliamente benchmarkeado por Meta | licencia comunitaria Llama 3.3 | Hugging Face y ecosistema amplio |
| mradermacher/Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B-i1-GGUF | 70,5 B | no disponible | sin benchmarks publicados | no disponible | GGUF con cuantizaciones ponderadas/imatrix |
| Modelos fusionados de 70B en el Hub (por ejemplo, otros merges de Llama 3.3) | 70 B tipico | no disponible | sin benchmarks publicados | variable | variable |

No se dispone de datos cuantitativos de rendimiento para comparar directamente; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Llama 3.3 y de un merge abliterado, es probable que herede sesgos del modelo original y que la supresion de mecanismos de rechazo aumente la exposicion a contenido sensible.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que midan fidelidad factual.
- Limitaciones de contexto e idioma: los metadatos solo declaran ingles; la longitud de contexto no esta especificada en la informacion disponible.
- Licencia no declarada: el Hub no indica licencia, lo que impide verificar condiciones de uso comercial; en produccion debe contactarse al autor o asumir que no existe permiso explicito.
- Modelo sin model card tecnica del merge: no hay documentacion sobre el proceso de fusion, los datasets ni las fases de alineacion, lo que dificulta la reproducibilidad.
- Origen "abliterated": la eliminacion de mecanismos de seguridad puede generar respuestas inapropiadas o nocivas; requiere moderacion externa obligatoria en cualquier despliegue.
- Cuantizaciones bajas (Q2_K, Q3_K): el propio autor advierte de menor calidad en Q3_K_M y recomienda Q4_K_S o Q4_K_M como opcion equilibrada.
- Q6_K y Q8_0 se distribuyen en dos particiones que deben concatenarse antes de su uso.
- Descargas muy bajas (159) y ningun "like": no existe evidencia comunitaria de calidad o estabilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B-GGUF
- Modelo base: https://huggingface.co/Darkhn-Graveyard/Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B
- Cuantizaciones ponderadas / imatrix: https://huggingface.co/mradermacher/Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B-i1-GGUF
- Pagina de vista general de mradermacher: https://hf.tst.eu/model#Abliterated-Unhinged-RP-Alpha-V1-Llama-3.3-70B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke citado en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
