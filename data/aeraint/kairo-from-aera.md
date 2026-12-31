# aeraint/kairo-from-aera

## Resumen

Kairo From Aera es un espacio de Hugging Face publicado por aeraint que no distribuye una sola red neuronal, sino un sistema agente construido alrededor de modelos open-weight preexistentes junto con herramientas y bucles de verificación. El Runtime del Space expone una interfaz Gradio con tres niveles seleccionables mediante la variable de entorno `KAIRO_TIER` (`moe`, `balanced` y `light`), cada uno mapeado a un modelo base distinto cuantizado en GGUF y cargado con memoria mapeada (mmap).

El proyecto se presenta como un "compañero de código" que opera en un bucle entender → planificar → actuar → verificar → informar: propone pasos ordenados, genera código, lo escanea y lo ejecuta contra pruebas de regresión antes de entregarlo. La documentación declara explícitamente que no es un modelo frontera entrenado desde cero ni un envoltorio de API, y que en el propio Space no puede editar ficheros locales ni ejecutar comandos en la máquina del usuario.

Su relevancia radica en el enfoque de despliegue: en lugar de un único modelo grande, ofrece tres niveles de compromiso entre RAM y calidad (de 1,1 GB a 10,3 GB) con los pesos descargándose en el primer turno de conversación. La ficha de Hugging Face indica 0 descargas y 0 likes en el momento de la consulta, con creación y última actualización el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: sistema agente sobre modelos base transformer de la familia Qwen3 / Qwen2.5-Coder segun el nivel seleccionado |
| Parametros totales | Variable segun tier: 30,5 B (tier `moe`), 4 B (tier `balanced`), 1,5 B (tier `light`) |
| Parametros activos | Aproximadamente 3 B por token en el tier `moe` (MoE con 128 expertos y router que activa unos pocos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS (tier `moe`), Q4_K_M (tier `balanced`), q4_k_m (tier `light`) |
| Idiomas soportados | Ingles y roman urdu, segun la model card |
| Licencia | Apache 2.0 (los tres modelos base citados son tambien Apache 2.0) |
| Formato de pesos | GGUF con carga mediante mmap |

## Arquitectura y entrenamiento

El sistema no incorpora entrenamiento propio documentado. La model card describe un envoltorio agente que delega la generación en tres modelos base publicados por terceros: Qwen3-30B-A3B-Instruct-2507 (arquitectura de mezcla de expertos, 30,5 B totales con unos 3 B activos por token), Qwen3-4B-Instruct-2507 y Qwen2.5-Coder-1.5B-Instruct. No se indica en la información disponible ningún proceso de ajuste fino, RLHF, DPO ni dataset de entrenamiento propietario.

La innovación técnica declarada está en la capa de orquestación y en el mecanismo de carga: los pesos se almacenan en GGUF cuantizado y se cargan con mmap, de modo que únicamente se paginan las porciones de pesos o los expertos MoE que cada token necesita, permaneciendo el resto en disco. El bucle agente incluye herramientas de escaneo estático, ejecución y verificación, un "patch gate" que rechaza las correcciones que eliminen funcionalidades existentes o rompan firmas, y una calculadora exacta (fracciones, enteros grandes, resolución simbólica) que resuelve las operaciones aritméticas fuera del modelo.

## Capacidades

- Planificación de agentes: descompone un objetivo en pasos ordenados y verificables antes de empezar a actuar.
- Generación de código: funciones, aplicaciones y scripts, con sugerencias de autocompletado de línea siguiente.
- Reparación de errores con verificación: cada corrección se escanea, se ejecuta contra pruebas de regresión y se rechaza si rompe firmas o elimina funcionalidades.
- Conversación multi-turno con memoria de sesión y sugerencia automática de tres preguntas siguientes como botones.
- Uso de herramientas (tool calling) dentro del bucle agente: escaneo estatico, ejecución verificación, patch gate y cálculo exacto.
- Razonamiento aritmetico y simbólico delegado a herramienta, no generado por el modelo.
- Capacidades multilingües limitadas al par ingles / roman urdu declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Reparación de errores en bases de código sensibles: el bucle de verificación ejecuta pruebas de regresión y rechaza parches que rompan firmas, lo que permite integrarlo en revisión de cambios antes de aplicar el parche.
- Generación de aplicaciones pequeñas desde una especificación en lenguaje natural: el planificador produce pasos ordenados y el generador produce el andamiaje de código, útil para prototipado rápido.
- Autocompletado de línea siguiente en editores y entornos ligeros: el tier `light` con Qwen2.5-Coder-1.5B en q4_k_m ocupa unos 1,1 GB y puede alimentar un servidor local de sugerencias sin GPU.
- Asistente conversacional en contextos de bajo recursos: el tier `balanced` con Qwen3-4B-Instruct-2507 en Q4_K_M (~2,5 GB) funciona en CPU convencional y cubre chat con memoria de sesión y preguntas de seguimiento.
- Cálculo exacto asistido dentro de flujos de ingeniería: la herramienta aritmética resuelve fracciones, enteros grandes y ecuaciones simbólicas, evitando errores de aritmética generados por el modelo en tareas de presupuestos o conversiones.
- Evaluación de despliegues cuantizados en entornos con RAM restringida: la conmutación por `KAIRO_TIER` permite medir latencia y calidad de IQ2_XXS, Q4_K_M y q4_k_m sobre el mismo caso de uso.
- Atención en inglés y roman urdu: el modelo soporta ese par de idiomas, adecuado para productos dirigidos a comunidades de habla urdu con interfaz en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas ni cifras de MMLU, HumanEval, GSM8K u otras evaluaciones, y la búsqueda web realizada no aporta datos sobre el modelo.

Los únicos indicadores de rendimiento declarados son cualitativos y de despliegue: la generación en CPU se sitúa en "unos pocos tokens por segundo", la primera conversación en el Space descarga el modelo del tier `balanced` y puede tardar minutos, y el tier `moe` resulta lento en máquinas con poca RAM porque los expertos activos llamados en caliente llenan la caché.

## Requisitos de hardware

- VRAM/RAM según tier: `light` ~1,1 GB; `balanced` ~2,5 GB; `moe` ~10,3 GB en disco más caché de RAM para los expertos activos.
- Memoria para el tier `moe`: 16 GB de RAM o más, o GPU con offload de expertos.
- GPU recomendadas: no disponible. La model card no menciona modelos concretos de GPU (A100, H100, RTX 4090 u otros).
- Cabe en consumer GPU: no se indica. El diseño está orientado a ejecución en CPU ordinaria en los tiers `balanced` y `light`; el tier `moe` requiere 16 GB+ de RAM.
- Opciones de despliegue: Space de Gradio incluido en el repositorio (`app.py`), ejecución local de los GGUF con mmap. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: unos pocos tokens por segundo en CPU; sin cifras para GPU.

## Comparativa con modelos similares

| Sistema | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairo From Aera | Agente con herramientas sobre modelos Qwen cuantizados en GGUF | 1,5 B / 4 B / 30,5 B según tier | No disponible | Apache 2.0 | Space de HF y pesos base en HF |
| Qwen3-4B-Instruct-2507 (base del tier `balanced`) | Modelo generativo generalista | 4 B | No disponible | Apache 2.0 | Pesos abiertos en HF |
| Qwen2.5-Coder-1.5B-Instruct (base del tier `light`) | Modelo de código | 1,5 B | No disponible | Apache 2.0 | Pesos abiertos en HF |
| Qwen3-30B-A3B-Instruct-2507 (base del tier `moe`) | MoE de propósito general | 30,5 B totales / ~3 B activos | No disponible | Apache 2.0 | Pesos abiertos en HF |

La diferencia principal respecto a los modelos base es que Kairo añade planificación, escaneo estático, ejecución y verificación, y una herramienta de cálculo exacto; a cambio, el nivel de cuantización IQ2_XXS del tier `moe` reduce la calidad frente a los pesos originales, tal como reconoce el propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se documenta ninguna evaluación de sesgo.
- Riesgo de alucinación: el autor lo mitiga parcialmente delegando la aritmética en una herramienta y verificando el código antes de entregarlo, pero el riguroso escaneo no cubre la veracidad del texto conversacional.
- Idiomas: sólo se declaran inglés y roman urdu; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: la longitud de ventana de los tres modelos base no se especifica en la información disponible.
- Ejecución en el Space: no puede editar ficheros del usuario ni ejecutar comandos en su máquina; entrega código verificado para aplicar manualmente.
- Compromiso de calidad en `moe`: la cuantización IQ2_XXS sacrifica calidad a cambio de tamaño, y el tier es lento en máquinas con poca RAM.
- Carga inicial: el primer chat descarga el modelo `balanced`, lo que puede llevar minutos.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada de los modelos base. Debe verificarse que no se añadan restricciones adicionales en el código del repositorio, que no se describe en la información disponible.
- Madurez del proyecto: 0 descargas y 0 likes en Hugging Face en la fecha de consulta; la documentación está en inglés y no incluye benchmarks, lo que dificulta la comparación objetiva.
- La búsqueda web asociada no ha devuelto resultados relacionados con Kairo ni con Aera, por lo que no existen fuentes externas de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aeraint/kairo-from-aera
- Paper: no disponible
- Repositorio de código: no disponible fuera del propio Space (`app.py`)
- Demo: el Space de Gradio incluido en el repositorio de Hugging Face
- Blog o documentación adicional: no disponible
- Resultado de la búsqueda web consultada: https://fr.mail.yahoo.com/overview/blog/black-friday-shopping-tips-from-yahoo-mail (no relacionado con el modelo)
