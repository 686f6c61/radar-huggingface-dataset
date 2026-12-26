# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2` es un modelo de lenguaje experimental desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la línea de investigación «semsimula». No es un transformer: se trata de un modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana (etiquetado por el autor como energy-based y physics-informed), con 8 capas de profundidad, arquitectura «fock-space» con registros de modo de Poisson y geometría riemanniana (geodésicas de Jacobi). El modelo pertenece a la «generación 3» del estudio escalonado (*ladder study*) del autor y fue entrenado con el mismo presupuesto que el resto de brazos de la escalera: 532.480.000 tokens de OpenWebText.

Su relevancia es metodológica más que de producto: el modelo forma parte de un experimento pre-registrado de ablación de mecanismos, diseñado para medir de forma pareada el efecto de los «pozos» de modo de Poisson (16 pozos con potencial gaussiano anisotrópico) a dos y a ocho capas. Con 76.600.361 parámetros, obtiene 48,55 de perplejidad en validación (bloque 512) sobre OpenWebText, un 1,46 % mejor que su gemelo sin pozos `SR2-NP-L8`, pero sigue un 10,17 % por detrás de un GPT-2 equivalente emparejado en anchura, profundidad y parámetros (44,07). Es, por tanto, un artefacto de investigación reproducible para estudiar dinámicas conservativas en generación de texto, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer / sin bloque de atencion; modelo conservativo de espacio de Fock con potencial escalar, dinamica de segundo orden (integrador BAOAB y cFC), registros de modo de Poisson (16 pozos) y geometria riemanniana (metricas de Jacobi, geodesicas) |
| Parametros totales | 76.600.361 (6.304 mas que SR2-NP-L8: 6.144 de centros de modo, 128 de profundidad por modo y capa, 32 de anchura y semivida por modo) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (libreria PyTorch; tamano del repo 1,2 GB) |
| Profundidad | 8 capas |
| Pozos de modo de Poisson | 16 |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos x 32 x 512) |
| Dataset | Skylion007/openwebtext |
| Pipeline | text-generation |
| Fuerza de pares | No (sin pair force enrutada) |

## Arquitectura y entrenamiento

El modelo abandona el bloque de atención y el transformer en favor de una formulación física: un modelo de lenguaje conservativo con potencial escalar, cuya dinámica se integra de forma exacta y amortiguada para los modos rigidos (flujo exacto sobre instrumentacion BAOAB) y en el que las parejas no actuan mediante fuerza de pares enrutada. Sobre esa base conservativa (el nucleo `SR2-NP-L8`), esta variante añade 16 pozos de modo de Poisson con potencial gaussiano anisotrópico integrados exactamente en el flujo amortiguado; los pozos son compartidos entre capas, con una profundidad por modo y capa, y una anchura y semivida por modo. La componente riemanniana (geodésicas, métrica de Jacobi) define el espacio sobre el que operan los modos. El autor describe el conjunto como «Fock-space» con etiquetas de mecanismo y ablación.

El entrenamiento utiliza exclusivamente OpenWebText, con el mismo corpus, tokenizador, lotes, calendario, tasa de aprendizaje y semilla que el resto de brazos de la escalera, de modo que todas las comparaciones son emparejadas paso a paso. Se consumieron 532.480.000 tokens en 32.500 pasos con lotes de 32 y bloques de 512. La salud del entrenamiento consta como limpia: sin pasos omitidos ni disparos de watchdog o de picos; la norma global del gradiente superó 1,0 en 4 de 662 pasos registrados (maximo 1,81 en el paso 18.800, recuperado inmediatamente), y hubo dos reanudaciones (paso 13.160 desde checkpoint de seguridad y paso 25.625 desde checkpoint manual) restaurando estado del optimizador y muestreador. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generacion de texto en ingles con etiqueta de pipeline `text-generation`.
- Modelado autoregresivo de secuencias con sentido fisico conservativo (decodificacion como integracion numerica).
- Research: el artefacto incluye datos de ablacion pre-registrada (estudio escalonado) para comparar mecanismos de pares, pozos y cFC/BAOAB.
- No dispone de atencion, por lo que no hay mecanismo de ventana de contexto clasico documentado.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision, audio, codigo ni matematicas.
- Idiomas: ingles, segun la model card.
- Capacidades especiales: ninguna de tipo *thinking mode* ni vision/audio; la especificidad es la arquitectura conservativa y la integracion exacta de modos.

## Casos de uso

- Investigacion reproducida de arquitecturas conservativas: reproducir la ablacion emparejada de pozos y profundidad con el mismo presupuesto de tokens para validar resultados publicados por el autor.
- Estudio de alternativas al transformer: usuarios que investigan modelos sin atención y modelos basados en energia pueden usar este checkpoint como base para experimentos de scaling y comparativas controladas.
- Academic toy modeling de fisica informada: la formulacion con potencial escalar, metricas de Jacobi y geodesicas permite probar el efecto de la geometria riemanniana en el modelado de lenguaje.
- Ablaciones de datos y mecanismos: el mismo nucleo SR2 con/sin pozos (L2 y L8) sirve para aislar el impacto de mecanismos sin reentrenar desde cero.
- Estudio de dinámicas de segundo orden: util para examinar integradores BAOAB y cFC en generacion autoregresiva.
- Base para experimentos de investigacion academic con OpenWebText y tokenizador fijo, dentro de entornos de reproducción controlada.
- Docencia en mecanica lagrangiana aplicada a machine learning: el modelo es un ejemplo tangible de modelo generativo de texto con formulacion fisica.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index; `verified: false`): perplejidad de validación en OpenWebText, bloque 512, «settled» = 48,55.

| Modelo | Capas | Pozos | Parametros | PPL settled | Diferencia vs este modelo |
|---|---:|---:|---:|---:|---:|
| **Este modelo (L8-PMX-K16-NP)** | 8 | 16 | 76.600.361 | **48,55** | — |
| SR2-NP-L8 | 8 | 0 | 76.594.057 | 49,27 | −1,46 % |
| PMX-K16-NP | 2 | 16 | 76.440.514 | 54,21 | −10,44 % |
| SR2-NP | 2 | 0 | 76.434.307 | 58,51 | −17,02 % |
| GPT-2 FF14 emparejado (misma anchura, profundidad y parámetros) | 8 | — | 76.614.144 | 44,07 | +10,17 % |
| GPT-2 W2 emparejado (calendario y LR de la escalera) | 8 | — | 33.691.776 | 48,37 | +0,37 % |
| GPT-2 emparejado (su propio cosine a 6e-4) | 8 | — | 33.691.776 | 49,81 | −2,53 % |

Origen de «settled»: media de las últimas tres evaluaciones 500 pasos (48,57; 48,69; 48,39). Mejor valor 46,75 en el paso 31.000; el autor indica que SR2-NP-L8 también desciende 47,43 en ese paso con los mismos lotes, por lo que el «mejor» es seleccionado por lote.

Efecto factorial documentado (2x2 de profundidad y pozos, mismo presupuesto): los pozos rebajan la perplejidad un 7,35 % a dos capas y un 1,46 % a ocho capas; la profundidad rebaja la perplejidad un 15,8 % sin pozos y un 10,4 % con pozos. En el programa larga duración de 2,13B tokens, L8-PMX-K16-NP-2B queda un 1,5 % por detrás de SR2-NP-L8-2B en el paso 25.000, y eliminar los pozos allí cuesta un +47 % (dato del autor para el brazo de 2B).

## Requisitos de hardware

- No hay datos publicados de VRAM ni de latencia en la model card; el repositorio pesa 1,2 GB y el modelo tiene 76,6 M de parámetros.
- VRAM aproximada para inferencia (estimación): en float32? no disponible; en bfloat16/float16 el peso ocupa aproximadamente 153 MB; en cuantización de 8 bits ~77 MB; en 4 bits ~38 MB (sin contar buffers de estado del integrador ni activaciones).
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en cualquier GPU consumer moderna, incluso en integradas modernas.
- Cabe en GPU consumer: sí, por tamaño; no hay recomendación publicada de cuales.
- Opciones de despliegue: `library_name: pytorch`; no hay integración confirmada con vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no disponible; al ser un modelo con integrador (BAOAB/cFC) y segundo orden, la generación puede ser más costosa por paso que una atención estándar; no hay medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Este modelo (L8-PMX-K16-NP)** | 76.600.361 | No disponible (512) | 48,55 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 | 76.594.057 | 512 | 49,27 | No disponible | Hugging Face (misma colección) |
| GPT-2 FF14 emparejado | 76.614.144 | No disponible | 44,07 | No disponible | Hugging Face (autor `dimitarpg13`) |
| GPT-2 W2 emparejado (escalera) | 33.691.776 | No disponible | 48,37 | No disponible | No disponible |

Los modelos de la escalera del mismo autor son la comparativa natural por compartir datos, tokenizador, pasos y semilla. Frente a GPT-2 estándar emparejado en parámetros, este modelo sigue un 10,17 % peor en perplejidad. No se dispone de comparación con otros modelos conservativos de terceros.

## Limitaciones y advertencias

- **Arquitectura no estándar:** sin atención ni transformer, portanto no es compatible con la mayoría de los toolkits de generación (transformers, vLLM, llama.cpp, TGI, Ollama salvo soporte propio); hay que cargar pesos PyTorch con el código del autor.
- **Rendimiento limitado:** 48,55 de perplejidad supera en un 10,17 % al GPT-2 emparejado de mismas dimensiones; no está pensado para calidad de texto de producción, sino para experimentos de mecanismo.
- **Idioma:** solo inglés.
- **Contexto:** solo se acredita evaluación con bloque 512; el comportamiento con secuencias más largas no está documentado.
- **Sesgos conocidos:** no documentados; OpenWebText hereda los sesgos del corpus y puede generar contenido sesgado o tóxico.
- **Alucinaciones:** sin evaluaciones de seguridad ni de veracidad; no se recomienda su uso en aplicaciones orientadas al usuario.
- **Licencia:** CC-BY-4.0 (atribución obligatoria y sin garantías), compatible con uso comercial si se respeta la atribución; los derechos del corpus OpenWebText pueden imponer condiciones adicionales.
- **Resultados no verificados:** los benchmarks están marcados `verified: false` en el model-index; el autor los representa como resultados propios en investigación pre-registrada.
- **Modelo de generación 3 y escalera en evolución:** la model card menciona brazos más recientes y un brazo de 2,13B tokens del que este modelo es variante «corta» y que se detuvo en el cribado; la selección de «mejor» paso en el paso 31.000 está condicionada al lote, según el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP-L8 (núcleo sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- PMX-K16-NP (2 capas con pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Variante 2B de este modelo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2-2b
- Variante 2B sin pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- GPT-2 emparejado FF14: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Brazo gpt2-matched (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
