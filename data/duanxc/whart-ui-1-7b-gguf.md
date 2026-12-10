# duanxc/whart-ui-1.7b-gguf

## Resumen

whart-ui-1.7b-gguf es un modelo ligero especializado en la toma de decisiones de acciones sobre interfaces web, desarrollado por el usuario duanxc como componente central de la herramienta de automatización de navegador whart-ui. Se trata de un ajuste fino del modelo base Qwen/Qwen3-1.7B (1.720.574.976 parámetros) que ha sido cuantizado a formato GGUF Q4_K_M, con un tamaño de fichero de aproximadamente 1,05 GB, lo que permite ejecutarlo localmente en GPU de consumo o incluso en CPU.

El modelo resuelve un problema muy concreto: dado el estado de una página web (elementos candidatos como botones, campos de formulario o selectores), decidir la siguiente acción de automatización entre click, fill, select o done. No es un modelo de propósito general, sino un policy model entrenado para emitir decisiones estructuradas en JSON que el CLI whart-ui interpreta para pilotar Playwright.

Su relevancia actual radica en que demuestra que un modelo de 1,7B parámetros, cuantizado a 4 bits y ejecutado en local, puede alcanzar un 94,25% de exact match en tareas de decisión de UI sobre páginas reales, con latencias de 84 a 172 ms por paso, superando ampliamente tanto al modelo base sin ajustar (42,53%) como a la versión anterior del ajuste (72,41%). Está publicado bajo licencia Apache-2.0 y soporta chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B), ajuste fino supervisado para decisiones de UI |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado en la configuración de llama-server; contexto nativo de Qwen3-1.7B no confirmado en la información disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M (único artefacto publicado) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 (el CLI whart-ui asociado es MIT) |
| Formato de pesos | GGUF (fichero Qwen3-1.7B-v2-open.Q4_K_M.gguf, 1.107.408.736 bytes) y Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7B parámetros, y se ha sometido a un ajuste fino supervisado orientado a la tarea de decisión de acciones web. La model card describe dos fases de entrenamiento: una primera etapa de ajuste general (whart-ui v1) y una segunda etapa (v2-open, este modelo) que mejora sustancialmente la precisión. El entrenamiento se realizó sobre datos de páginas web reales, con un conjunto de candidatos por página cuya mediana es de 25 elementos y un máximo de 50.

Según la información del autor, antes del ajuste fino se ejecutó un proceso de desensibilización y reentrenamiento completo, de modo que el modelo no contiene dominios internos, datos de negocio ni información personal, y el conjunto de entrenamiento no se publica. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal no reside en la arquitectura, sino en el formato de salida estructurado (JSON con acción, elemento y valor) y en el modo de razonamiento desactivado (reasoning off) recomendado para garantizar estabilidad del JSON y baja latencia.

## Capacidades

- Decisión de acciones de automatización web: emite acciones click, fill, select y done sobre elementos de una página.
- Salida estructurada en JSON, pensada para ser consumida por el CLI whart-ui y por Playwright.
- Comprensión de estado de UI a partir de listas de candidatos (elementos con atributos, texto y roles).
- Soporte bilingüe chino e inglés, con capacidad de generalización a sitios en inglés no vistos (zero-shot).
- Integración con llama.cpp y Ollama mediante el artefacto GGUF y el Modelfile incluido.
- Modo de razonamiento desactivable (etiquetas think) para priorizar latencia y estabilidad del formato.
- No se documentan capacidades de visión, audio, tool calling general ni razonamiento multi-paso fuera del bucle de decisión de UI.

## Casos de uso

- Automatización de pruebas end-to-end: el modelo puede sustituir selectores frágiles en suites de Playwright decidiendo el siguiente elemento a clicar o rellenar a partir del DOM serializado, reduciendo el mantenimiento de tests ante cambios de UI.
- Rellenado de formularios web: dado un formulario con campos y valores, el modelo emite acciones fill y select con el elemento y el valor correctos, útil en procesos de alta de usuarios o back-office.
- Navegación guiada por instrucciones en lenguaje natural: el CLI whart-ui combina la instrucción del usuario con el estado de la página y el modelo decide el paso siguiente, lo que permite flujos como "inicia sesión y descarga la factura".
- Scraping interactivo de sitios con JavaScript: al poder decidir clics sobre elementos dinámicos, se usa para llegar a contenido que requiere interacción previa (pestañas, desplegables, paginación).
- Asistentes de accesibilidad y RPA ligera: ejecución local en CPU o GPU de consumo para automatizar tareas repetitivas en el navegador del usuario sin enviar datos a la nube.
- Monitorización sintética de aplicaciones: bots que recorren flujos críticos de una web periódicamente y verifican que los elementos esperados están presentes y accionables.
- Prototipado de agentes de navegador en investigación: base ligera y de código abierto para experimentar con políticas de decisión de UI sin depender de modelos grandes.

## Benchmarks y rendimiento

Evaluación con llama-server en Q4_K_M sobre tareas disjuntas (n=87), según la model card:

| Modelo | Exact Match | Op Acc | Elem Acc | Val Acc | Select Acc | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base sin ajustar) | 42,53% (37/87) | 64,37% | 46,27% | 50,00% | 45,45% (5/11) | 173 ms |
| whart-ui v1 (ajuste etapa 1) | 72,41% (63/87) | 86,21% | 70,15% | 60,71% | 27,27% (3/11) | 166 ms |
| whart-ui v2-open (este modelo) | 94,25% (82/87) | 98,85% | 92,54% | 96,43% | 90,91% (10/11) | 172 ms |

Además, la model card reporta que en sitios en inglés no vistos (zero-shot, n=300, BF16) la etapa 1 pasó del 18,33% del modelo base al 67,00%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 a 1,5 GB con la cuantización Q4_K_M, más overhead de contexto (4K tokens).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema, aunque el modelo está pensado para el extremo bajo del espectro.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (mediante el Modelfile incluido) y el CLI whart-ui, que orquesta la instalación y ejecución.
- Latencia y throughput: entre 84 y 172 ms por paso de decisión según la model card; latencia mediana de 172 ms en la evaluación con llama-server Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whart-ui-1.7b-gguf | 1,7B | 4096 (config. recomendada) | Decisión de acciones de UI | Apache-2.0 | GGUF en HF y ModelScope |
| Qwen3-1.7B (base) | 1,7B | no disponible en la información | Modelo generalista | Apache-2.0 | HF |
| whart-ui v1 | 1,7B | no disponible en la información | Ajuste etapa 1 para UI | no disponible | no disponible |

No se dispone en la información proporcionada de comparaciones con otros agentes de navegador de tamaño similar (por ejemplo, modelos especializados en grounding de UI de otros autores), por lo que la comparativa se limita al modelo base y a la versión previa del propio ajuste.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en decisión de acciones de UI; no es adecuado para generación de texto general, código o razonamiento abierto.
- Los errores residuales (5/87 en la evaluación) se deben principalmente a desviaciones en flujos largos con cambio de página y a confusión entre controles similares; el autor recomienda usar la opción --fallback de whart-ui en sitios desconocidos y complejos.
- Solo se publica una cuantización Q4_K_M; no hay versiones BF16, Q8 ni Q5 en el repositorio, lo que limita el ajuste fino de precisión frente a latencia.
- Idiomas soportados limitados a chino e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación de elementos o valores en páginas con estructuras muy distintas a las de entrenamiento; conviene validar las acciones antes de ejecutarlas en entornos de producción.
- El conjunto de entrenamiento no se publica, lo que dificulta la auditoría de sesgos y la reproducibilidad del ajuste.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el CLI whart-ui es MIT y el modelo depende de Qwen3-1.7B, cuyos términos deben respetarse en la cadena de atribución.
- Fecha de creación del repositorio: 7 de diciembre de 2026, con 226 descargas y 2 likes en el momento de la consulta; la comunidad es todavía muy reducida.

## Enlaces

- Hugging Face: https://huggingface.co/duanxc/whart-ui-1.7b-gguf
- GitHub del proyecto whart-ui: https://github.com/duanxiangchun/whart-ui
- Paquete npm: https://www.npmjs.com/package/whart-ui
- ModelScope: https://modelscope.cn/models/duanxc/whart-ui-1.7b-gguf
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
