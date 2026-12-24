# mudler/Flint-v1.1-abliterated-APEX-GGUF

## Resumen

Flint-v1.1-abliterated-APEX-GGUF es la distribucion cuantizada en formato GGUF del modelo Flint v1.1 en su variante abliterated (sin mecanismos de rechazo), publicada por el equipo de LocalAI bajo el usuario mudler. Flint 1.1 es un modelo Mixture-of-Experts orientado a agentes de programacion, desarrollado originalmente por Recursive, con 39,8 mil millones de parametros totales y aproximadamente 2,5 mil millones activos por token. Esta publicacion aplica la metodologia APEX (Adaptive Precision for EXpert Models) para cuantizar el modelo base `orcarouter/Flint-v1.1-abliterated`, que a su vez es una modificacion de terceros de `RecursiveSI/flint-v1.1`.

La relevancia de esta ficha radica en que ofrece ocho niveles de cuantizacion (desde 12,42 GB hasta 28,60 GB) que permiten ejecutar un MoE de casi 40B en hardware de consumo y estaciones de trabajo, manteniendo una ventana de contexto de 262.144 tokens. La cuantizacion APEX diferencia por rol de tensor y posicion de capa: los expertos enrutados, que concentran la mayor parte de los pesos pero solo activan unos pocos por token, se comprimen con mayor agresividad, mientras que las primeras y ultimas capas y el experto compartido conservan mayor precision.

Es importante senalar que estos archivos son una vista previa no evaluada: el autor no ha publicado medidas de perplejidad, KL ni benchmarks. El unico control realizado fue una prueba de carga y generacion de texto coherente con un prompt corto sobre dispersion atmosferica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion de ventana deslizante y capas de atencion completa intercaladas |
| Parametros totales | 39.785.287.456 (aprox. 39,8B) |
| Parametros activos | Aprox. 2,5B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS, Q5_K, Q4_K, Q3_K, IQ2_S, IQ2_XXS (segun tier); variantes con imatrix APEX v2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo por tier) |

Detalle de los archivos publicados:

| Archivo | Tamano | Descripcion |
|---|---|---|
| Flint-v1.1-abliterated-APEX-Quality.gguf | 24,99 GB | Expertos de capas intermedias en IQ4_XS |
| Flint-v1.1-abliterated-APEX-I-Quality.gguf | 24,99 GB | Igual que Quality, con imatrix |
| Flint-v1.1-abliterated-APEX-Balanced.gguf | 28,60 GB | Expertos de capas intermedias en Q5_K; el tier mas grande |
| Flint-v1.1-abliterated-APEX-I-Balanced.gguf | 28,60 GB | Igual que Balanced, con imatrix |
| Flint-v1.1-abliterated-APEX-Compact.gguf | 18,47 GB | Expertos en Q4_K y Q3_K |
| Flint-v1.1-abliterated-APEX-I-Compact.gguf | 18,47 GB | Igual que Compact, con imatrix |
| Flint-v1.1-abliterated-APEX-I-Mini.gguf | 14,84 GB | Expertos en Q3_K e IQ2_S; solo con imatrix |
| Flint-v1.1-abliterated-APEX-I-Nano.gguf | 12,42 GB | Expertos IQ2 hasta IQ2_XXS; el mas pequeno, solo con imatrix |

## Arquitectura y entrenamiento

Flint 1.1 consta de 49 capas: las dos primeras son densas y el resto emplea 256 expertos enrutados con 6 activos por token, mas un experto compartido. La mayoria de capas de atencion usan ventana deslizante, con una capa de atencion completa a intervalos regulares. El modelo razona antes de responder, por lo que requiere un limite de tokens generosos. El autor de la ficha original recomienda consultar la model card de `RecursiveSI/flint-v1.1` para las recomendaciones de muestreo y resultados publicados por los autores.

Sobre el entrenamiento no se dispone de informacion en la documentacion proporcionada: no se detallan el numero de tokens, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. La cuantizacion APEX se aplico sobre una conversion a BF16 de los pesos de `orcarouter/Flint-v1.1-abliterated`, no sobre los pesos originales sin modificar de Flint. La metodologia APEX ajusta la precision por rol de tensor y posicion de capa: las capas primera y ultima mantienen mayor precision, las intermedias se comprimen mas, el experto compartido se conserva en alta precision y la atencion sigue el mismo gradiente. Los archivos con prefijo `I-` incorporan una imatrix APEX v2 para guiar la cuantizacion.

## Capacidades

- Generacion de texto conversacional y de codigo, con enfoque en agentes de programacion.
- Razonamiento previo a la respuesta (modo de pensamiento implicito en el modelo, que alarga la salida).
- Ventana de contexto de 262.144 tokens, adecuada para repositorios y conversaciones extensas.
- Soporte de arquitectura MoE con activacion dispersa: 6 de 256 expertos por token.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card.
- Capacidades de agente y razonamiento multi-paso: el modelo esta disenado para agentes de codigo, aunque no se detallan mecanismos especificos.
- Variante abliterated: se eliminan o atenuan los mecanismos de rechazo del modelo original, por lo que reduce negativas a peticiones.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistentes de programacion integrados en el IDE: el modelo puede mantener contexto de un repositorio completo gracias a los 262.144 tokens de ventana y generar codigo con razonamiento previo; su tamano activo de 2,5B permite respuestas con latencia razonable en hardware local.
- Revision de codigo en pipelines de CI/CD: la ventana larga permite analizar diffs extensos y multiples archivos en una misma peticion, y el formato GGUF se integra con llama-server para exponer una API compatible con OpenAI.
- Agentes autonomos de refactorizacion: la arquitectura MoE ofrece capacidad de modelo de ~40B con coste computacional de ~2,5B activos, lo que facilita ciclos iterativos multi-paso sin agotar presupuesto de inferencia.
- Entornos de desarrollo con privacidad estricta (on-premise): al ejecutarse con llama.cpp o LocalAI sobre hardware local (por ejemplo, una DGX Spark con 122 GB de memoria unificada), permite procesar codigo propietario sin salir de la red corporativa.
- Generacion de documentacion tecnica a partir de codigo fuente: la combinacion de contexto largo y capacidades de texto permite resumir modulos y APIs extensas en una sola pasada.
- Prototipado de asistentes conversacionales sin filtros de contenido: la variante abliterated esta pensada para casos donde se requiere reducir rechazos en dominios como investigacion de seguridad o red teaming, con licencia Apache 2.0 que permite uso comercial.
- Evaluacion de cuantizaciones en investigacion: los ocho tiers permiten estudiar el compromiso entre tamano (12,42 GB a 28,60 GB) y calidad de generacion en modelos MoE, aunque el propio autor advierte que no se han medido metricas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ninguna medida de perplejidad, KL ni benchmark, y que el unico control realizado fue una prueba de generacion de texto coherente con un prompt corto sobre dispersion atmosferica. El autor remite a la model card de `RecursiveSI/flint-v1.1` para los resultados y recomendaciones de muestreo del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,42 GB (tier Nano) y 28,60 GB (tier Balanced) de pesos, mas la memoria adicional para el contexto KV, cuya magnitud exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: el autor ha probado la cuantizacion con `llama-cli` y `llama-server` en CPU para los archivos sin imatrix y en GPU para los archivos `I-`. No se indican modelos concretos de GPU; si se menciona la NVIDIA DGX Spark (122 GB de memoria unificada) como hardware local del cuantizador, capaz de alojar MoE de clase 30-50B.
- Cabe en GPU de consumo: los tiers Nano (12,42 GB), Mini (14,84 GB) y Compact (18,47 GB) pueden caber en tarjetas de 16-24 GB de VRAM, como una RTX 4090, sujeto al espacio del contexto KV.
- Opciones de despliegue: llama.cpp (requiere build b11803 o posterior; las pruebas se hicieron con `b12973-59b716523`) mediante llama-cli y llama-server con `-ngl 99 --jinja`; LocalAI 5.1.1 o posterior, que integra un llama.cpp con soporte para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

Comando de ejemplo proporcionado por el autor:

```bash
llama-cli -m Flint-v1.1-abliterated-APEX-Balanced.gguf -p "Your prompt" -ngl 99 --jinja
```

```bash
local-ai run huggingface://mudler/Flint-v1.1-abliterated-APEX-GGUF/Flint-v1.1-abliterated-APEX-Balanced.gguf
```

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-APEX-GGUF (esta ficha) | 39,8B | Aprox. 2,5B | 262.144 | Apache 2.0 | Cuantizacion APEX en GGUF, 8 tiers de 12,42 a 28,60 GB; sin benchmarks publicados |
| RecursiveSI/flint-v1.1 | No disponible | No disponible | No disponible | Apache 2.0 (según la ficha: "as for the upstream model") | Modelo original de Recursive; la model card remite a el para benchmarks y recomendaciones de muestreo |
| orcarouter/Flint-v1.1-abliterated | No disponible | No disponible | No disponible | Apache 2.0 | Variante abliterated de terceros; origen de los pesos cuantizados en esta publicacion |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Archivos no evaluados: la model card advierte que no se han realizado medidas de perplejidad, KL ni benchmarks; solo una prueba de generacion con un prompt corto.
- La variante abliterated elimina o reduce los mecanismos de rechazo: puede producir contenido sensible que el modelo original rechazaria; el cuantizador (LocalAI) no realizo ni evaluo la modificacion subyacente.
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- Riesgo de alineacion heredado: al proceder de una modificacion de terceros sobre un modelo tambien cuantizado por terceros, la cadena base -> abliterated -> GGUF introduce dos capas de cambios no auditadas por el autor original.
- Requiere versiones recientes de las herramientas: llama.cpp build b11803 o posterior y LocalAI 5.1.1 o posterior para el soporte de arquitectura.
- Los tiers con prefijo `I-` (imatrix) solo existen en las variantes I-* para Mini y Nano; los tiers sin imatrix no estan disponibles para Mini ni Nano.
- Limite de contexto: aunque la ventana es de 262.144 tokens, la memoria KV adicional puede hacer inviable truncar el contexto completo en GPUs de consumo.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin verificacion.
- En la model card se incluyen enlaces de donacion (Patreon, Buy Me a Coffee, GitHub Sponsors) que no forman parte tecnica del modelo; se recomienda tratarlos como contenido promocional del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Flint-v1.1-abliterated-APEX-GGUF
- Modelo base (abliterated): https://huggingface.co/orcarouter/Flint-v1.1-abliterated
- Revision concreta del modelo base citada en la card: https://huggingface.co/orcarouter/Flint-v1.1-abliterated/tree/4a3ea86e16cbad88720f3ab0cb83c35b9ad50d00
- Modelo original de Recursive: https://huggingface.co/RecursiveSI/flint-v1.1
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
