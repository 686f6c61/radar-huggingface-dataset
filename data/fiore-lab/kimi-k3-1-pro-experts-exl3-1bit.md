# fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit

## Resumen

Repositorio de cuantizacion parcial de los expertos enrutados (routed experts) del modelo MoE `moonshotai/Kimi-K3.1-Pro`, creado por el usuario `fiore-lab`. No es un modelo completo: contiene unicamente las matrices `w1`, `w2` y `w3` de los 82.432 expertos repartidos en 92 capas MoE (896 expertos por capa), cuantizadas con EXL3 en modo trellis a K=1 (aproximadamente 1 bit por peso). El resto del modelo (embeddings, normas, router, capa de salida y modulos no-expertos) debe tomarse del checkpoint original o del repositorio complementario `fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit`.

El proposito es habilitar la ejecucion de Kimi K3.1-Pro en un cluster de 4 nodos DGX Spark manteniendo los 82.432 expertos residentes en memoria, usando los expertos a 1 bit como "suelo" de memoria y elevando dinamicamente a 2, 3 o 4 bits los expertos que cada prompt activa, mediante los conjuntos de expertos a 2 bits y los dos conjuntos residuales (ARQ-R1 y ARQ-R2). El repositorio no tiene `config.json` ni tokenizador y no carga de forma autonoma en `transformers` ni en `exllamav3`; esta disenado para el motor K3.1 del paquete `ExpertAtlas-Kimi-K3.1-Pro`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (block-sparse MoE) derivada de Kimi-K3.1-Pro; 92 capas MoE con 896 expertos por capa, capa 0 densa |
| Parametros totales | no disponible (82.432 expertos cuantizados a 1 bit; el modelo base no declara cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa prompts de 2.048 tokens) |
| Tipos de cuantizacion | EXL3 K=1 (trellis, `mcg`), 1 bit por peso en los expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro-license` (heredada del modelo base) |
| Formato de pesos | safetensors (1.472 ficheros bajo `exl3-1-v3/`, 343,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 92 capas de mezcla dispersa (block-sparse MoE) y 896 expertos por capa. La capa 0 es un MLP denso sin expertos. Este repositorio cuantiza exclusivamente los tensores `w1`, `w2` y `w3` de cada experto: `w1` y `w3` con forma trellis `[224, 192, 16]` (con `suh` de 3.584 y `svh` de 3.072 elementos en fp16) y `w2` con trellis `[192, 224, 16]` (con `suh` de 3.072 y `svh` de 3.584). El particionado en ficheros `rank0..rank7` es simplemente un reparto por `E % 8` (112 expertos por fichero); las matrices no estan divididas para paralelismo tensorial.

La cuantizacion se realizo con EXL3 (exllamav3 1.6.6, trellis `mcg`) a K=1, calibrando con 1.024 secuencias de 2.048 tokens (unos 2,0 millones de tokens de texto y chat). Para cada experto se calculo su propia matriz Hessiana a partir de una pasada de referencia del modelo original sobre el conjunto de calibracion, y se cuantizo contra ella. Se calibraron los 82.432 expertos (mediana de 28.429 filas de calibracion por experto; 390 expertos con menos de 3.584 filas, minimo de 23) y ningun matriz cayo a "fallback". Los errores proxy medianos fueron 0,0925 en `w1`, 0,0985 en `w3` y 0,1099 en `w2` (percentil 95: 0,1556, 0,1595 y 0,1645; maximos: 0,1901, 0,1940 y 0,2261), aproximadamente 4,7 veces los de los expertos a 2 bits y 20 veces los de los expertos a 3 bits.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Kimi-K3.1-Pro, condicionados a que el motor cargue los modulos no-expertos del checkpoint original o del repositorio complementario a 5 bits.
- No es un modelo autonomo: no incluye embeddings, router, normas ni capa de salida, por lo que no puede ejecutar inferencia por si solo.
- Los expertos enrutados se activan de forma selectiva por token; el motor puede elevar los expertos usados a 2, 3 o 4 bits combinando este repositorio con los conjuntos a 2 bits y los residuales ARQ-R1 y ARQ-R2.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible, aunque el modelo base podria soportarlas.
- Idiomas soportados no disponibles.

## Casos de uso

- Despliegue de Kimi-K3.1-Pro en un cluster de 4 nodos DGX Spark: este repositorio actua como capa de memoria que mantiene los 82.432 expertos residentes a 1 bit, mientras los expertos activos por prompt se elevan a 2, 3 o 4 bits con los conjuntos complementarios. Es el escenario para el que fue disenado.
- Investigacion sobre cuantizacion extrema de MoE: permite estudiar el impacto de cuantizar expertos individuales a 1 bit con Hessian por experto, comparando `proxy_err` entre los conjuntos de 1, 2 y 3 bits calibrados con las mismas Hessianas.
- Evaluacion de estrategias de precision adaptativa: el paquete permite medir KL y acuerdo top-1 en modo 1-pass (0,0931 / 89,62 %) frente a 2-pass (0,0261 / 94,83 %), util para disenar politicas de elevacion de precision bajo restricciones de memoria.
- Servicio de inferencia de baja latencia en hardware limitado: con 4 nodos DGX Spark se obtienen unos 465-568 tok/s de prefill para 2.048 tokens y 24-61 tok/s de decodificacion en modo 1-pass, adecuado para prototipos y pruebas de concepto.
- Reproduccion de benchmarks de cuantizacion: el conjunto de logits del profesor `brandonmusic/Kimi-K3.1-Pro-Teacher-Logits` permite reproducir las metricas KL y acuerdo top-1 por dominio publicadas en el paquete.
- Integracion en pipelines de investigacion con el motor K3.1: los ficheros se colocan bajo `<root>/source/` y el motor (R4 o posterior) los localiza por nombre, lo que facilita experimentar con configuraciones de 4, 8 y 12 nodos.

## Benchmarks y rendimiento

Las metricas publicadas corresponden al paquete completo de 4 nodos (este repositorio mas los expertos a 2 bits y los residuales R1/R2), no a este repositorio de forma aislada. Se miden contra los logits de vocabulario completo del modelo sin modificar, sobre el primer corte de cada uno de los 11 dominios del conjunto de logits del profesor (2.048 tokens por corte), en las 9.121 posiciones escritas por el asistente.

| Configuracion | KL (nat/token) | Acuerdo top-1 |
|---|---:|---:|
| 4 nodos, decodificacion 1-pass (la mayoria de selecciones caen en experto a 1 bit) | 0,0931 | 89,62 % |
| 4 nodos, decodificacion 2-pass (modo de alta precision del paquete) | 0,0261 | 94,83 % |
| 8 nodos: expertos a 2 bits + R1/R2 | 0,0150 | 95,77 % |
| 12 nodos: expertos EXL3 a 3 bits, 21 % en MXFP4 | 0,0071 | 97,54 % |

Rendimiento en 4 DGX Spark: prefill de un prompt de 2.048 tokens a 465-568 tok/s; decodificacion a 24-61 tok/s en modo 1-pass y 13,5-14,4 tok/s en modo 2-pass. En esa configuracion, 77.976 expertos residen en pesos de 1 bit y 4.456 en 2 bits.

## Requisitos de hardware

- Almacenamiento: 343,8 GB para los 1.472 ficheros de este repositorio (115,8 GB segun el tamano de repo informado por Hugging Face; la model card indica 343,8 GB, discrepancia no resuelta en la informacion disponible).
- VRAM/RAM: el escenario de referencia es un cluster de 4 nodos DGX Spark con todos los expertos en memoria; no se detalla el reparto de memoria por nodo.
- GPU recomendadas: DGX Spark (4 nodos para el modo 1+2+ARQ; 8 nodos para 2 bits + residuales; 12 nodos para 3 bits). No se indica compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el modelo base y el formato EXL3 no estan pensados para GPU de consumo en este repositorio.
- Opciones de despliegue: motor K3.1 del paquete `ExpertAtlas-Kimi-K3.1-Pro` (R4 o posterior). No carga en `transformers` ni en `exllamav3` de forma autonoma.
- Latencia y throughput: prefill 465-568 tok/s para 2.048 tokens; decodificacion 24-61 tok/s (1-pass) y 13,5-14,4 tok/s (2-pass) en 4 DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit` (este) | no disponible (82.432 expertos a 1 bit) | no disponible | EXL3 K=1 | kimi-k3.1-pro-license | Hugging Face, 0 descargas |
| `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit` | no disponible | no disponible | EXL3 2 bits | kimi-k3.1-pro-license | Hugging Face |
| `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit` | no disponible | no disponible | EXL3 3 bits | kimi-k3.1-pro-license | Hugging Face |
| `moonshotai/Kimi-K3.1-Pro` (base) | no disponible | no disponible | pesos originales | kimi-k3.1-pro-license | Hugging Face |

Los tres repositorios de expertos comparten calibracion (mismas Hessianas), por lo que sus `proxy_err` son comparables directamente. El conjunto a 1 bit tiene un error proxy mediano de 0,0925 en `w1`, frente a 0,0195 del conjunto a 2 bits y 0,0047 del conjunto a 3 bits. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: carece de `config.json`, tokenizador, embeddings, router, normas y capa de salida; no puede cargarse en `transformers` ni en `exllamav3` de forma autonoma.
- La cuantizacion a 1 bit es muy agresiva: el error proxy es unas 4,7 veces el de los expertos a 2 bits y unas 20 veces el de los expertos a 3 bits; los expertos a 1 bit no estan pensados para usarse solos.
- Las metricas de calidad publicadas corresponden al paquete completo de 4 nodos, no a este repositorio aislado; no hay evaluacion independiente de estos pesos por separado.
- Licencia `kimi-k3.1-pro-license` heredada del modelo base: es necesario revisar sus terminos antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- Discrepancia entre el tamano de repo informado por Hugging Face (115,8 GB) y el indicado en la model card (343,8 GB); conviene verificar el contenido descargado con `SHA256SUMS`.
- Riesgo de alucinacion, sesgos e idiomas soportados no disponibles en la informacion proporcionada.
- El particionado `rank0..rank7` no es paralelismo tensorial; las matrices estan completas en cada fichero, lo que limita el reparto entre GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Expertos no-expertos EXL3 5 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit
- Expertos EXL3 2 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit
- Expertos EXL3 3 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit
- Residual ARQ-R1 3 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit
- Residual ARQ-R2 4 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R2-4bit
- Paquete motor K3.1: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
- Benchmarks del paquete: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/benchmarks/BENCHMARKS_en.md
- Conjunto de logits del profesor: https://huggingface.co/datasets/brandonmusic/Kimi-K3.1-Pro-Teacher-Logits
