# lixdj/pingshui-gpt

## Resumen

Pingshui-GPT es un modelo de lenguaje generativo de pequeno tamano (29,4 millones de parametros) desarrollado por el usuario lixdj, disenado especificamente para la generacion de poesia clasica china. Se trata de un modelo entrenado desde cero, a nivel de caracter, que combina un transformer decoder-only con un sistema de decodificacion restringida basado en las tablas de rima Pingshui (平水韵), el sistema tradicional de clasificacion tonal y rimatica empleado en la poesia clasica china. El modelo se publica junto con su codigo, interfaz web, Docker y scripts de entrenamiento y evaluacion en un repositorio de GitHub.

El modelo resuelve un problema muy concreto: la generacion de formas poeticas clasicas chinas (quintillas y septillas de cuatro versos, versos regulados de cinco y siete caracteres, estilo antiguo y ci de la dinastia Song) respetando estrictamente las reglas de prosodia, rima y paralelismo. Para ello incorpora una cabeza de prosodia (Prosody Head) y un pipeline de decodificacion restringida mas reranking multidimensional que fuerza el cumplimiento de las reglas metricas durante la generacion.

Su relevancia radica en que demuestra que un modelo diminuto, entrenado desde cero sobre un corpus de 320.756 poemas deduplicados (unos 22,33 millones de caracteres procedentes del Complete Tang Poetry, Complete Song Poetry y Complete Song Ci), puede alcanzar un 100% de cumplimiento estricto de prosodia cuando se combina con decodificacion restringida, superando a modelos mas grandes sin esas restricciones. La arquitectura emplea RoPE, RMSNorm, SwiGLU y QK-Norm, con un block_size de 256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT) a nivel de caracter, con RoPE, RMSNorm, SwiGLU, QK-Norm y cabeza de prosodia |
| Parametros totales | 29,39 M (checkpoint v10_sm_hq); variante mini_gpt_v9 de 5,65 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (block_size del checkpoint v10); 128 tokens en mini_gpt_v9 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (clasico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo principal (v10_sm_hq) es un transformer decoder-only de 10 capas, 8 cabezas de atencion y dimension de modelo 448, con un block_size de 256. Incorpora RoPE para el codificado posicional, RMSNorm en lugar de LayerNorm, activacion SwiGLU y QK-Norm. Ademas, anade una cabeza de prosodia especifica para modelar las restricciones metricas de la poesia clasica. La variante mini_gpt_v9, mas pequena, usa 6 capas, 6 cabezas, dimension 240, block_size 128 y activacion GELU.

El entrenamiento se realizo desde cero sobre un corpus de 320.756 poemas clasicos deduplicados (aproximadamente 22,33 millones de caracteres), compuesto por el Complete Tang Poetry, el Complete Song Poetry y el Complete Song Ci. El checkpoint v10_sm_hq se sometio a un preentrenamiento completo seguido de un ajuste fino curricular sobre un subconjunto de alta calidad (HQ) de 148.476 poemas, alcanzando una perplejidad de 37,20 en el conjunto de validacion (holdout). Existe ademas una variante alineada mediante DPO (v10_sm_dpo.pt). La innovacion tecnica principal es el pipeline de decodificacion restringida por rima Pingshui combinado con reranking multidimensional (N=5), que fuerza el cumplimiento de las reglas de prosodia y rima durante la inferencia.

## Capacidades

- Generacion de poesia clasica china en cinco formas: quintilla de cuatro versos (5jj), septilla de cuatro versos (7jj), verso regulado de cinco caracteres (5lv), verso regulado de siete caracteres (7lv), estilo antiguo (gushi) y ci de la dinastia Song (ci, con condicionamiento mediante [CIPAI]).
- Decodificacion restringida por las tablas de rima Pingshui (constrained decoding), que garantiza el cumplimiento de las reglas de rima y tono.
- Reranking multidimensional para seleccionar la mejor candidata entre varias generaciones (N=5), mejorando el paralelismo semantico y reduciendo la tasa de bigramas fuera de distribucion (OOD).
- Modelado de prosodia mediante cabeza dedicada (Prosody Head).
- Generacion a nivel de caracter, adecuada para el chino clasico.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al chino clasico; no se documenta soporte de otros idiomas.

## Casos de uso

- Generacion de poemas clasicos para fines educativos: el modelo puede producir quintillas o septillas de cuatro versos respetando la rima Pingshui, util para materiales didacticos de literatura clasica china.
- Composicion asistida de ci de la dinastia Song: mediante condicionamiento con [CIPAI], el modelo genera ci ajustados a la melodia y estructura metricas solicitadas, adecuado para talleres de escritura poetica.
- Investigacion en generacion restringida: sirve como banco de pruebas para estudiar decodificacion restringida y reranking en dominios con reglas formales estrictas, dado su tamano reducido y su codigo abierto.
- Demostraciones interactivas: la interfaz web y el servidor incluidos permiten desplegar una demo de generacion poetica en un servidor modesto, gracias a sus 29,4 M de parametros.
- Filtrado y validacion de poesia: la cabeza de prosodia y el pipeline de evaluacion pueden reutilizarse para verificar el cumplimiento metrico de poemas generados por otros sistemas.
- Experimentacion con ajuste fino: al ser un modelo pequeno entrenado desde cero, es viable reentrenarlo o ajustarlo en hardware de consumo para explorar variantes estilisticas o corpus poeticos alternativos.
- Generacion de contenido cultural: produccion de poemas clasicos para aplicaciones de patrimonio cultural, calendarios o publicaciones divulgativas.

## Benchmarks y rendimiento

Resultados del benchmark estricto publicado en la model card (v9 frente a v10_sm_hq):

| Modelo | Modo de decodificacion | Formato OK | Prosodia estricta OK | Fuera de rima ↓ | Rima duplicada ↓ | Paralelismo semantico ↓ | Bigrama OOD ↓ |
|---|---|---:|---:|---:|---:|---:|---:|
| mini_gpt_v9 (5,65M) | Baseline | 95,0% | 55,0% | 27,5% | 17,5% | 2,5% | 0,0307 |
| v10_sm_hq (29,4M) | Baseline | 100,0% | 75,0% | 5,0% | 12,5% | 2,5% | 0,0200 |
| v10_sm_hq (29,4M) | Constrained | 100,0% | 100,0% | 0,0% | 0,0% | 2,5% | 0,0307 |
| v10_sm_hq (29,4M) | Rerank (N=5) | 100,0% | 100,0% | 0,0% | 0,0% | 0,0% | 0,0070 |

Perplejidad en holdout del checkpoint v10_sm_hq: 37,20.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (29,4 M de parametros, aproximadamente 118 MB en fp32); el repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (scripts incluidos), servidor web propio (src/server.py), Docker (segun el repositorio de GitHub). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, se espera una latencia muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pingshui-GPT (v10_sm_hq) | 29,39 M | 256 | Poesia clasica china con decodificacion restringida Pingshui | MIT | Hugging Face + GitHub |
| mini_gpt_v9 | 5,65 M | 128 | Version ligera del mismo proyecto | MIT | Incluido en el repo |
| Modelos genericos de texto en chino | no disponible | no disponible | Generacion general, sin restricciones de prosodia | variable | variable |

No se dispone de datos de benchmarks de modelos de proposito general comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio proyecto.

## Limitaciones y advertencias

- Modelo diminuto (29,4 M de parametros) con contexto de solo 256 tokens; no apto para tareas de proposito general ni conversacion.
- Entrenado exclusivamente sobre poesia clasica china; el vocabulario y el estilo estan acotados a ese dominio y no generalizan a chino moderno ni a otros idiomas.
- Riesgo de alucinacion y de contenidos semanticamente incoherentes pese al cumplimiento formal; el benchmark muestra un 2,5% de fallo en paralelismo semantico incluso con reranking.
- El cumplimiento estricto de prosodia depende del pipeline de decodificacion restringida y reranking; sin esas tecnicas, la tasa de prosodia estricta baja al 75%.
- Sesgos conocidos: no documentados en la informacion disponible; al derivarse de corpus historicos, puede reflejar sesgos culturales de la literatura clasica.
- Licencia MIT para codigo y pesos, lo que permite uso comercial; los datos de entrenamiento son de dominio publico (chinese-poetry, MIT), pero conviene verificar la atribucion.
- No se documentan cuantizaciones oficiales ni integracion con frameworks de inferencia estandar; el despliegue requiere el codigo del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/lixdj/pingshui-gpt
- Repositorio GitHub: https://github.com/saudademjj/pingshui-gpt
- Release v10.0: https://github.com/saudademjj/pingshui-gpt/releases/tag/v10.0
- Corpus chinese-poetry: https://github.com/chinese-poetry/chinese-poetry
