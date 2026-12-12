# MubitLabs/Mubit-Frontend-Gemma4-31B-VLM

## Resumen

Mubit-Frontend-Gemma4-31B-VLM es un modelo multimodal de tipo vision-language especializado en ingenieria frontend, desarrollado por MubitLabs. Se construye a partir de `google/gemma-4-31B-it` mediante lo que el autor denomina "weight-space programming" (programacion en el espacio de pesos), una tecnica que compila habilidades de dominio directamente en los pesos del modelo en lugar de recurrir a fine-tuning convencional o adaptadores. El objetivo es elevar de forma drastica la calidad del codigo HTML/CSS/JS generado a partir de capturas de pantalla o especificaciones de interfaz.

El modelo aborda un problema concreto: los modelos generalistas multimodales generan codigo frontend funcional pero con frecuencia fallan en requisitos de estructura semantica, responsividad y accesibilidad. Segun la model card, la tasa de exito estricta en pruebas verificadas con Playwright y axe-core pasa del 6,2 % en el modelo base al 90,6 % en esta variante, manteniendo el resto de capacidades multimodales. Cuenta con 31.273.088.876 parametros (aproximadamente 31,3 mil millones) y se distribuye bajo licencia Apache-2.0.

Es relevante para equipos que necesitan convertir disenos visuales en implementaciones web verificables automaticamente, con compatibilidad estandar con `transformers` y `vLLM` (`trust_remote_code=False`, sin hooks de runtime personalizados). La fecha de creacion del repositorio es diciembre de 2026 y el tamano del repo es de 63,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de google/gemma-4-31B-it |
| Parametros totales | 31.273.088.876 (aprox. 31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card usa bfloat16 en los ejemplos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer multimodal de Google DeepMind que procesa entradas de imagen y texto (`image-text-to-text`). Sobre esa base, MubitLabs aplica "weight-space programming", una metodologia que, segun el autor, compila politicas, habilidades de dominio y guardrails directamente en los pesos con "zero forgetting matematicamente acotado". No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO especificas para esta variante.

Los datos de entrenamiento se declaran exclusivamente de licencia permisiva: `HuggingFaceM4/WebSight` (CC-BY-4.0), `xcodemind/webcode2m_purified` (CC-BY-4.0) y especificaciones de UI responsivas bajo Apache-2.0. La evaluacion se realiza sobre conjuntos held-out: `SALT-NLP/Design2Code-hf` (ODC-By, solo evaluacion) y especificaciones de UI no vistas. La innovacion tecnica destacable es la preservacion de las capacidades generales del modelo base mientras se especializa en frontend, manteniendo compatibilidad estandar con `transformers` y `vLLM`.

## Capacidades

- Generacion de codigo frontend: produce HTML, CSS y JavaScript a partir de capturas de pantalla o especificaciones textuales de interfaz.
- Razonamiento visual: interpreta imagenes de disenos y las traduce a estructura DOM semantica valida (96,9 % en el benchmark global).
- Accesibilidad web: genera marcado conforme a WCAG, auditado con axe-core 4.10.2 (`wcag2a`, `wcag2aa`, `best-practice`).
- Responsividad: mantiene cero desbordamiento horizontal en viewports de escritorio (1440x900) y movil (375x812).
- Conversacion multimodal multi-turno: pipeline `image-text-to-text` con soporte conversacional.
- Compatibilidad con tooling estandar: `transformers` (`AutoModelForImageTextToText`) y `vLLM` sin `trust_remote_code`.
- Capacidades generales multimodales heredadas del modelo base (no cuantificadas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Conversion de disenos a codigo (screenshot-to-code): a partir de una captura de Figma o de una web de referencia, el modelo genera HTML/CSS/JS con estructura semantica valida, aprovechando su 87,5 % de exito estricto en el suite Design2Code.
- Generacion de interfaces accesibles: en equipos con requisitos de cumplimiento WCAG, el modelo produce marcado que pasa auditorias axe-core, reduciendo el trabajo manual de remediacion de accesibilidad.
- Prototipado rapido de landing pages responsivas: dada una especificacion textual de UI, genera paginas que se renderizan sin desbordamiento en escritorio y movil, adecuado para validacion temprana de disenos.
- Automatizacion de pipelines de QA frontend: integrado en un flujo con Playwright headless y axe-core, permite generar y verificar componentes de forma automatica antes de revision humana.
- Generacion de componentes de sistema de diseno: el modelo puede producir fragmentos de UI conformes a guias de estilo y estructura semantica, utiles para bibliotecas internas de componentes.
- Migracion y modernizacion de interfaces: a partir de capturas de pantallas legacy, reconstruye implementaciones web actualizadas y responsivas.
- Asistencia en entornos de desarrollo: como modelo conversacional multimodal, puede responder preguntas sobre una captura de interfaz y proponer correcciones de codigo en el mismo hilo.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion held-out con Playwright headless + axe-core 4.10.2). Benchmark global N=32 (16 Design2Code + 16 especificaciones de UI no vistas):

| Metrica | Base (gemma-4-31B-it) | Mubit-Frontend-Gemma4-31B-VLM | Delta |
|---|---|---|---|
| All Checks Pass (estricto) | 6,2 % | 90,6 % | +84,4 pp |
| Composite Verifier Score | 0,7754 | 0,9135 | +0,1381 |
| Estructura DOM semantica valida | 9,4 % | 96,9 % | +87,5 pp |
| Cero errores de consola/pagina | 100,0 % | 100,0 % | 0,0 pp |
| Cero desbordamiento horizontal (desktop + movil) | 100,0 % | 100,0 % | 0,0 pp |
| axe-core WCAG pass (0 criticos y 0 graves) | 93,8 % | 93,8 % | 0,0 pp |
| Media de violaciones graves axe-core (menor es mejor) | 0,062 | 0,031 | -0,031 |

Suite A: screenshot-to-code held-out (Design2Code-hf, N=16):

| Metrica | Base | Mubit | Delta |
|---|---|---|---|
| All Checks Pass | 12,5 % | 87,5 % | +75,0 pp |
| Composite Verifier Score | 0,6642 | 0,8424 | +0,1782 |
| Similitud visual | 0,1571 | 0,5084 | +0,3513 |
| SSIM | 0,1848 | 0,5714 | +0,3866 |
| F1 de tokens de texto visible | 0,0827 | 0,3360 | +0,2533 |
| axe-core WCAG pass | 87,5 % | 93,8 % | +6,2 pp |

Suite B: especificaciones de UI responsivas y accesibles held-out (N=16):

| Metrica | Base | Mubit | Delta |
|---|---|---|---|
| All Checks Pass | 0,0 % | 93,8 % | +93,8 pp |
| Composite Verifier Score | 0,8867 | 0,9846 | +0,0979 |
| Estructura DOM semantica valida | 0,0 % | 100,0 % | +100,0 pp |
| Cero errores de consola | 100,0 % | 100,0 % | 0,0 pp |
| Cero desbordamiento (desktop + movil) | 100,0 % | 100,0 % | 0,0 pp |
| axe-core WCAG pass | 100,0 % | 93,8 % | -6,2 pp |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62-64 GB para los pesos completos (31,3 B parametros), mas overhead de activaciones y cache KV.
- GPU recomendadas: H100 80 GB (una sola GPU viable en bf16), A100 80 GB, o configuracion multi-GPU con tensor parallelism (la model card muestra `--tensor-parallel-size 2`).
- En consumer GPU: no cabe en RTX 4090 (24 GB) en bf16; requeriria cuantizacion agresiva (no documentada en la informacion disponible) o descarga parcial, por lo que no es viable de forma practica en GPUs de consumo.
- Opciones de despliegue: `vLLM` (comando documentado con `--dtype bfloat16`), `transformers` (`AutoModelForImageTextToText` con `device_map="auto"`). Soporte de llama.cpp/Ollama/GGUF: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Frontend-Gemma4-31B-VLM | 31,3 B | no disponible | Frontend multimodal (screenshot-to-code, WCAG) | Apache-2.0 | Hugging Face |
| google/gemma-4-31B-it (base) | 31,3 B | no disponible | Multimodal generalista | Apache-2.0 | Hugging Face |
| Alternativas de screenshot-to-code open-weight | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos especializados en frontend no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base.

## Limitaciones y advertencias

- El benchmark publicado es de tamano reducido (N=32 en total, 16 por suite), por lo que las cifras deben interpretarse con cautela y no generalizarse sin validacion propia.
- La suite B muestra una ligera perdida en axe-core WCAG pass (93,8 % frente a 100 % del base), lo que indica que la especializacion no mejora uniformemente todas las metricas de accesibilidad.
- La similitud visual en screenshot-to-code (0,5084) y el SSIM (0,5714) siguen siendo moderados: la fidelidad pixel a pixel respecto al diseno original no es alta.
- Riesgo de alucinacion en la generacion de codigo y en la interpretacion de imagenes: no se documentan tasas de error fuera de los benchmarks de frontend.
- Idiomas soportados: no documentados; la evaluacion se centra en generacion de codigo (agnostica al idioma natural) y no se aportan datos multilingues.
- Longitud de contexto: no documentada, lo que dificulta planificar casos de uso con documentos o capturas extensas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (Apache-2.0 segun la model card) y la procedencia de los datos de entrenamiento declarados.
- La metodologia "weight-space programming" no se detalla tecnicamente en la informacion disponible; la afirmacion de "zero forgetting" procede del autor y no esta verificada de forma independiente.
- El modelo esta disenado para frontend; su uso en otras tareas depende de las capacidades heredadas del base, no cuantificadas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Frontend-Gemma4-31B-VLM
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia del modelo base: https://ai.google.dev/gemma/docs/gemma_4_license
- Plataforma Mubit: https://beta.mubit.ai
- Dataset Design2Code: https://huggingface.co/datasets/SALT-NLP/Design2Code-hf
- Dataset WebSight: https://huggingface.co/datasets/HuggingFaceM4/WebSight
- Dataset webcode2m_purified: https://huggingface.co/datasets/xcodemind/webcode2m_purified
- Resumen de benchmarks: https://huggingface.co/MubitLabs/Mubit-Frontend-Gemma4-31B-VLM/blob/main/benchmark_summary.json
