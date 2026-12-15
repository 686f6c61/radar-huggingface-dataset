# duanxc/whart-ui-1.7b-gguf

## Resumen

whart-ui-1.7b-gguf es un modelo especializado en la toma de decisiones de acciones sobre interfaces web (GUI agent / browser agent), desarrollado por el usuario duanxc como fine-tuning de Qwen/Qwen3-1.7B. Su propósito es servir como motor de decisión para la herramienta de automatización web whart-ui, emitiendo acciones estructuradas en JSON (click, fill, select, screenshot y done) a partir del estado de la página y del historial reciente de pasos.

El modelo se distribuye en formato GGUF con cuantización Q4_K_M (1,03 GiB), lo que permite ejecutarlo localmente en GPU de consumo o incluso en CPU con latencias declaradas de entre 82 y 175 ms por paso de decisión. La versión v3-open incorpora soporte nativo de la acción screenshot, seguimiento de historial de hasta 24 pasos y entrenamiento con trayectorias largas de 14 a 51 pasos (CRUD completo, validación de login, cambio de permisos entre cuentas).

Su relevancia actual radica en que demuestra que un modelo de 1,7B parámetros puede alcanzar un 94,25 % de Exact Match en su conjunto de validación específico, superando ampliamente al modelo base (42,53 %), lo que lo convierte en una alternativa ligera y desplegable en local frente a agentes de navegador basados en modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa -c 4096 |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor reporta resultados tambien en FP16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (pesos); la CLI whart-ui usa MIT |
| Formato de pesos | GGUF (Qwen3-1.7B-v3-open.Q4_K_M.gguf, 1.107.408.736 bytes); tambien Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,72B parámetros, y se somete a un fine-tuning supervisado orientado a la generación de acciones JSON para automatización de navegador. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, aunque la model card indica que se emplearon trayectorias largas de 14 a 51 pasos con escenarios de CRUD completo, validación de anomalías de login y cambio de permisos entre cuentas, con un split Task-Disjoint y un proceso de anonimización completo previo al reentrenamiento (sin dominios internos, datos de negocio, credenciales reales ni información personal).

La innovación técnica principal es la especialización en un espacio de acciones cerrado de cinco operaciones (click, fill, select, screenshot, done) con salida JSON estricta (el autor reporta un 100 % de validez JSON en el conjunto de evaluación de flujos largos) y un mecanismo de seguimiento de historial de hasta 24 pasos recientes para razonamiento multi-paso. El autor recomienda desactivar el modo de razonamiento (reasoning off, reasoning-budget 0) en llama.cpp para garantizar la estabilidad del JSON y baja latencia, lo que sugiere que el modelo conserva la capacidad de emitir etiquetas think heredada de Qwen3 pero que no es necesaria para su tarea.

## Capacidades

- Toma de decisiones de acciones web: emite objetos JSON con las operaciones click, fill, select, screenshot y done.
- Seguimiento de historial de horizonte largo: hasta 24 pasos recientes de contexto de acciones.
- Soporte nativo de captura de pantalla como acción (screenshot con nombre de archivo) antes de finalizar con done.
- Razonamiento multi-paso orientado a flujos de trabajo web (formularios, listados, filtros, CRUD).
- Capacidad multilingüe limitada a chino e inglés, tanto en instrucciones como en interfaces.
- Integración con tooling de automatización: pensado para Playwright a través de la CLI whart-ui.
- Salida JSON estructurada con tasa de validez del 100 % reportada en el conjunto de flujos largos.
- No se reportan capacidades de visión, audio ni tool calling genérico fuera del espacio de acciones propio del agente.

## Casos de uso

- Pruebas end-to-end de aplicaciones web: el modelo decide cada acción (rellenar campos, pulsar botones, seleccionar opciones) sobre Playwright, con hasta 24 pasos de historial, lo que permite cubrir flujos de CRUD completos sin escribir selectores manuales.
- Automatización de back-office y paneles de administración: en el conjunto de validación v2_val (formularios y listados) obtiene un 94,25 % de Exact Match en Q4_K_M, adecuado para tareas repetitivas de alta frecuencia donde la latencia de 166 ms por paso es aceptable.
- Generación de evidencias de prueba: la acción screenshot nativa permite capturar pantallas con nombre durante la ejecución y finalizar con done, útil en pipelines de QA que requieren adjuntar capturas a los informes.
- Validación de flujos de login y control de permisos: el entrenamiento incluye escenarios de anomalías de login y cambio de cuenta, por lo que puede usarse para verificar que un usuario sin permisos no accede a vistas restringidas.
- Agente de navegador en local con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama sobre un GGUF de 1,03 GiB, no requiere enviar datos de la página a servicios externos, lo que encaja en entornos con datos sensibles.
- Automatización de sitios en inglés con zero-shot: en Mind2Web (11 sitios no vistos, 300 muestras) el modelo alcanza un 64,67 % de Exact Match y un 94,67 % de precisión de operación en FP16, lo que lo hace viable para prototipos sobre dominios desconocidos.
- Integración en CI/CD: la CLI whart-ui se instala vía npm y expone comandos de ejecución con URL e instrucción, de modo que puede lanzarse desde un pipeline para regresiones de UI.
- Flujos largos con fallback: para casos de más de 20 pasos o con múltiples cuentas y aserciones, el autor recomienda usar whart-ui con --plan auto --fallback, combinando el modelo con planificación externa.

## Benchmarks y rendimiento

Comparativa horizontal con llama-server Q4_K_M sobre el conjunto de validación Task-Disjoint (n=87):

| Modelo | Exact Match | Op Acc | Elem Acc | Val Acc | Select Acc | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base, sin fine-tuning) | 42,53 % (37/87) | 64,37 % | 46,27 % | 50,00 % | 45,45 % (5/11) | 173 ms |
| whart-ui v1 (fine-tuning genérico) | 72,41 % (63/87) | 86,21 % | 70,15 % | 60,71 % | 27,27 % (3/11) | 166 ms |
| v2-open (Q4_K_M) | 94,25 % (82/87) | 98,85 % | 92,54 % | 96,43 % | 90,91 % (10/11) | 172 ms |
| v3-open (Q4_K_M) | 94,25 % (82/87) | 98,85 % | 92,54 % | 96,43 % | 100,0 % (11/11) | 166 ms |

Evaluación completa de v3-open (FP16 frente a Q4_K_M):

| Benchmark | Muestras | FP16 | Q4_K_M (llama-server) | Notas |
|---|---:|---:|---:|---|
| Flujos largos de empresa (CRUD/login/screenshot/permisos) | 116 | 91,38 % (106/116) | 87,93 % (102/116), 175 ms | screenshot 11/11 en FP16, 10/11 en Q4; JSON válido 100 % |
| Formularios y listados de back-office (v2_val) | 87 | 96,55 % (84/87) | 94,25 % (82/87), 166 ms | select 11/11, done 20/20 |
| UI genérica en chino (generic_zh) | 78 | 100,0 % (78/78) | 100,0 % (78/78), 82 ms | sin regresión en formularios, botones y filtros |
| Sitios en inglés no vistos (Mind2Web, 11 sitios) | 300 | 64,67 % (194/300) | no disponible | Op Acc 94,67 % (base sin fine-tuning: 18,33 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB para el peso Q4_K_M, más overhead de contexto; el autor no publica cifras de VRAM pico, por lo que el dato exacto no está disponible.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en cualquier GPU de consumo con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en GPU de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M; también se reporta ejecución en CPU local con latencias de 82 a 175 ms por paso.
- Opciones de despliegue: llama.cpp (llama-server, ejemplo con -c 4096 --reasoning off --reasoning-budget 0), Ollama (mediante el Modelfile incluido) y la CLI whart-ui (npm install -g whart-ui).
- Latencia y throughput: latencia mediana por paso de 166 ms en el conjunto v2_val, 175 ms en flujos largos y 82 ms en UI genérica en chino; el rango global declarado es de 82 a 175 ms por paso. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whart-ui-1.7b-gguf (v3-open) | 1,72B | No disponible (ejemplo con 4096) | 94,25 % Exact Match en v2_val (n=87) | Apache-2.0 | Hugging Face, ModelScope, npm (whart-ui) |
| Qwen/Qwen3-1.7B (base) | 1,72B | No disponible en la información | 42,53 % Exact Match en v2_val (n=87) | Apache-2.0 | Hugging Face |
| whart-ui v1 | 1,72B (base Qwen3-1.7B) | No disponible | 72,41 % Exact Match en v2_val (n=87) | Apache-2.0 | No disponible como artefacto público en la información |
| whart-ui v2-open | 1,72B (base Qwen3-1.7B) | No disponible | 94,25 % Exact Match en v2_val; select 90,91 % | Apache-2.0 | Versión anterior del mismo repositorio |

No se dispone de datos de comparación con otros agentes de navegador de la misma categoría (por ejemplo, modelos basados en Qwen2.5-VL o agentes propietarios) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un espacio de acciones cerrado (click, fill, select, screenshot, done); no es un asistente general y su uso fuera de tareas de automatización web no está respaldado por evaluaciones.
- El rendimiento cae de forma notable en sitios en inglés no vistos: 64,67 % de Exact Match en Mind2Web frente al 94,25 % en el conjunto de validación propio, por lo que la generalización zero-shot a dominios desconocidos es limitada.
- En flujos largos (más de 20 pasos, múltiples cuentas o aserciones) el autor recomienda explícitamente usar planificación automática con fallback; el modelo solo no garantiza el cierre de tareas complejas.
- La cuantización Q4_K_M introduce una pérdida medible frente a FP16: 87,93 % frente a 91,38 % en flujos largos y 94,25 % frente a 96,55 % en v2_val.
- El soporte multilingüe se limita a chino e inglés; no hay evaluación en castellano ni en otros idiomas.
- Riesgo de alucinación en la selección de elementos cuando el DOM o la instrucción son ambiguos; no se publican métricas de calibración ni de abstención.
- La longitud de contexto no está documentada en la model card; el ejemplo de llama-server usa 4096 tokens, por lo que contextos mayores no están validados.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo se distribuye como artefacto de un proyecto personal con 499 descargas y 2 likes en el momento de la consulta, sin garantías de mantenimiento ni soporte.
- El autor declara que el entrenamiento se realizó sobre datos anonimizados y que el conjunto de entrenamiento no se publica, por lo que no es posible auditar la composición del dataset.
- El modelo conserva la capacidad de emitir etiquetas think de Qwen3; el autor recomienda desactivarlas para evitar inestabilidad en la salida JSON.

## Enlaces

- Hugging Face: https://huggingface.co/duanxc/whart-ui-1.7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- GitHub del proyecto: https://github.com/duanxiangchun/whart-ui
- Paquete npm: https://www.npmjs.com/package/whart-ui
- ModelScope: https://modelscope.cn/models/duanxc/whart-ui-1.7b-gguf
