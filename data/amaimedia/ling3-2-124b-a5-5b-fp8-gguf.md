# AMAImedia/Ling3.2-124B-A5.5B-FP8-GGUF

## Resumen

Ling3.2-124B-A5.5B-FP8-GGUF es una cuantizacion en formato GGUF, con pesos parcialmente en FP8, del modelo Ling-3.2-air desarrollado por inclusionAI (Alibaba). Se trata de un modelo de lenguaje multimodal nativo con arquitectura MoE hibrida (linear attention y gated MLA) de 124 000 millones de parametros totales y 5 500 millones activos por token, lo que permite una inferencia relativamente economica pese al tamano del modelo completo. Esta version concreta la publica AMAImedia como parte de su plataforma de doblaje multilingue NOESIS, reempaquetando los pesos originales y los GGUF de bartowski.

El modelo esta orientado a automatizacion de flujos de trabajo, razonamiento sobre documentos profesionales y tareas de terminal, con mejoras notables frente a su predecesor Ling-3.0-flash-VL en benchmarks de agencia y analisis documental. Su contexto nativo alcanza los 262 144 tokens, lo que lo hace adecuado para procesar expedientes largos, codebases o conversaciones multi-turno extensas.

Es relevante ahora porque combina una ventana de contexto muy amplia, capacidades multimodales y un coste de activacion bajo (5,5B parametros) bajo licencia MIT, lo que facilita su despliegue tanto en infraestructura de centro de datos como, con cuantizaciones agresivas, en hardware mas modesto. La disponibilidad en GGUF amplia el acceso a entornos de inferencia locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida linear (KDA + Gated MLA, proporcion 5:1) |
| Parametros totales | 127 920 654 544 (~124B) |
| Parametros activos | 5,5B |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | GGUF (multiples niveles), pesos parciales en FP8 |
| Idiomas soportados | zh, en, ru, vi, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Ling-3.2-air emplea una arquitectura transformer MoE hibrida con 35 capas de atencion linear KDA y 7 capas de Gated MLA en proporcion 5:1, mas 2 capas densas. El modelo cuenta con 512 expertos enrutados y 1 experto compartido, activando 8 expertos por token. La dimension oculta es 2560, el tamano intermedio de experto 768, el de las capas densas 6144, con 32 cabezas de atencion y un vocabulario de 157 184 tokens. Esta configuracion permite un modelo de gran capacidad con un coste de computo por token propio de un modelo de ~5,5B.

El modelo es multimodal nativo, compartiendo arquitectura con Ling-3.0-flash-VL. El entrenamiento incluye etapas de ajuste supervisado y optimizacion preferencial, si bien la informacion proporcionada no detalla el numero exacto de tokens de preentrenamiento ni la composicion del dataset. Entre las innovaciones destacables figuran la decodificacion especulativa MTP (NEXTN), soportada de serie en SGLang, y optimizaciones de decodificacion para GPUs Hopper. Los parsers de razonamiento y tool calling se resuelven automaticamente como `ling3` a partir de la plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre documentos profesionales y expedientes largos.
- Capacidades multimodales (vision) heredadas de la arquitectura VL.
- Tool calling y function calling con parser dedicado (`ling3`).
- Ejecucion de tareas de agente en terminal (Terminal-Bench), con soporte para flujos de automatizacion.
- Razonamiento cuantitativo y analisis de datos estructurados (evaluaciones Harvey LAB-AA y GDP.pdf).
- Soporte multilingue en 30 idiomas, incluidos espanol, ingles, chino, ruso, japones, arabe o coreano.
- Modo de razonamiento explicito mediante etiquetas think.
- Decodificacion especulativa MTP para acelerar la generacion.

## Casos de uso

- Automatizacion de doblaje multilingue: el modelo puede gestionar la traduccion y adaptacion de guiones entre los 30 idiomas soportados, con contexto de 262K tokens para mantener coherencia en episodios o peliculas completas; es el escenario original de la plataforma NOESIS.
- Analisis de documentos legales y financieros: procesa expedientes extensos y realiza extraccion de clausulas y resumenes con trazabilidad, aprovechando su rendimiento en Harvey LAB-AA (87,7 % de criterios superados).
- Agentes de automatizacion de terminal: ejecuta y razona sobre comandos de shell en pipelines de CI/CD, con una tasa de exito del 27 % en Terminal-Bench 4.0, util para tareas de aprovisionamiento o depuracion.
- Atencion al cliente multi-turno: mantiene conversaciones largas con contexto persistente gracias a la ventana de 262K tokens, adecuado para soporte tecnico con historial extenso.
- Asistente de codigo en produccion: tool calling integrado y contexto amplio permiten integrarlo en entornos de desarrollo para revision de repositorios completos y generacion de parches.
- Analisis de datos cuantitativo: interpreta tablas, graficos e informes financieros y genera resumenes con calculos, apoyandose en sus capacidades multimodales.
- Traduccion y localizacion de documentacion tecnica: cobertura de 30 idiomas con terminologia especializada, util para equipos distribuidos.

## Benchmarks y rendimiento

| Benchmark | Ling-3.2-air | Ling-3.0-flash-VL (predecesor) |
|---|---|---|
| AutomationBench-AA | 61 % | 15,7 % |
| GDP.pdf (all-pass) | 16 % | 8,4 % |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 |
| Terminal-Bench 4.0 | 27 % | 0 % |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| Harvey LAB-AA v1.1 (criterios) | 87,7 % | no disponible |
| Harvey LAB-AA v1.1 (all-pass) | 8,3 % / 0,8 % tras control de alucinacion | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP8/BF16 ronda los 124-250 GB; las cuantizaciones GGUF de menor precision reducen el requisito, aunque el repo completo ocupa 263,8 GB.
- GPU recomendadas: 4x H20-3e o H200 (141 GB) para contexto de 256K con tensor parallelism 4; en tarjetas de 80 GB (H100/H800) se recomienda `--tp 8`.
- Nodos Blackwell (B300/GB300) de 4 GPUs tambien soportados.
- En GPU de consumo: no cabe completo; las cuantizaciones GGUF de baja precision pueden ejecutarse parcialmente en RAM/VRAM combinadas, pero con latencia alta.
- Despliegue: SGLang es la opcion recomendada (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`), con soporte de decodificacion especulativa NEXTN; tambien compatible con llama.cpp y Ollama a traves de los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-air (este) | 124B totales / 5,5B activos | 262 144 | MIT | HF, ModelScope, GGUF |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion documentado: en Harvey LAB-AA el all-pass cae del 8,3 % al 0,8 % tras el control de alucinacion de material, lo que indica que el modelo puede fabricar referencias en tareas legales.
- El rendimiento en tareas de terminal es limitado (27 % en Terminal-Bench 4.0), insuficiente para automatizacion sin supervision.
- Aunque soporta 30 idiomas, la calidad puede variar; el modelo esta optimizado principalmente para chino e ingles.
- Esta version concreta es una cuantizacion de terceros (AMAImedia sobre bartowski); la fidelidad respecto al modelo original puede degradarse en las cuantizaciones mas agresivas.
- Requiere `--trust-remote-code` en SGLang por el codigo personalizado del modelo.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos originales de inclusionAI.
- El modelo esta orientado a texto y vision; no se documentan capacidades de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Ling3.2-124B-A5.5B-FP8-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.2-air
- GGUF de bartowski: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Hugging Face de inclusionAI: https://huggingface.co/inclusionAI
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- AMAImedia: https://AMAImedia.com
- X: https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/djbionicl
