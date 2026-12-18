# mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF

## Resumen

Fara-1.5-4B-Heretic-Uncensored-i1-GGUF es una colección de cuantizaciones GGUF con calibración imatrix del modelo Fara-1.5-4B-Heretic-Uncensored, publicada por el cuantizador mradermacher. El modelo original, desarrollado por FerroLoop, es una variante "abliterated" y "decensored" de un modelo multimodal de visión-lenguaje de 4.000 millones de parámetros orientado a computer-use y automatización de navegador (web-agent). La versión "Heretic" aplica técnicas de "capability-healing" y "authorization-healing" mediante LoRA para recuperar capacidades tras el proceso de abliteración.

El modelo está pensado para agentes que interactúan con interfaces gráficas: interpretar capturas de pantalla, razonar sobre el estado de una página web o aplicación y emitir acciones de ratón y teclado. Al estar cuantizado en GGUF con imatrix, puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, lo que lo hace relevante para desarrolladores que quieren desplegar agentes de automatización de navegador en local sin depender de APIs propietarias.

La ficha describe la cuantización i1-GGUF publicada por mradermacher; los detalles de arquitectura y entrenamiento del modelo base no están documentados en la información disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer multimodal (visión-lenguaje); detalles internos no disponibles |
| Parámetros totales | 4B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, IQ4_XS, Q6_K, entre otras |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (i1 imatrix); repositorio estático adicional en GGUF sin imatrix |

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura interna del modelo base Fara-1.5-4B-Heretic-Uncensored: se desconoce si emplea attention estándar, atención lineal, decodificación especulativa u otras innovaciones. Los tags indican que es un modelo multimodal de visión-lenguaje ("vision-language", "multimodal") con capacidades de computer-use y web-agent, y que el proceso de "Heretic" incluye LoRA de "capability-healing" y "authorization-healing" aplicado sobre una versión abliterated/decensored.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. La cuantización i1-GGUF ha sido generada por mradermacher con calibración imatrix (archivo `.imatrix.gguf` incluido en el repositorio) para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes y capturas de pantalla (visión-lenguaje multimodal).
- Computer-use y control de interfaz gráfica: interpretación de pantallas y emisión de acciones de ratón y teclado.
- Automatización de navegador (browser-automation) y agentes web.
- Razonamiento multi-paso orientado a agentes ("magentic").
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades multilingües: solo inglés según el campo `language`.
- Modo "uncensored"/abliterated: el modelo ha sido modificado para reducir rechazos, con LoRA de recuperación de capacidades.

## Casos de uso

- Automatización de tareas repetitivas en navegador: el modelo puede recibir capturas de pantalla de una web y decidir clics, relleno de formularios o navegación entre páginas, integrándose en un bucle de agente con herramientas de control de ratón/teclado.
- Agentes de computer-use en local: al ejecutarse en GGUF con llama.cpp u Ollama, permite desplegar agentes que operan sobre aplicaciones de escritorio sin enviar datos a APIs externas, útil en entornos con requisitos de privacidad.
- Testing automatizado de interfaces web: el modelo puede inspeccionar el estado visual de una aplicación y generar acciones para recorrer flujos de usuario, complementando suites de pruebas E2E.
- Asistentes de accesibilidad: interpretación de pantallas y generación de instrucciones o acciones para usuarios con dificultades motoras o visuales.
- Prototipado de agentes de investigación web: extracción y navegación guiada por objetivos sobre sitios con estructura variable, usando la capacidad multimodal para leer el estado de la página.
- Evaluación de modelos abliterated en investigación: la variante Heretic con LoRA de "capability-healing" sirve como caso de estudio sobre cómo recuperar capacidades tras el proceso de abliteración, útil para investigadores de alineación y seguridad.
- Despliegue en edge/consumer GPU: las cuantizaciones Q4_K_M (2,8 GB) o Q5_K_M (3,1 GB) permiten ejecutar el modelo en GPUs de consumo para prototipos de agentes de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización del repositorio): aproximadamente 1,6 GB para IQ1_S/IQ1_M; 1,7-1,9 GB para IQ2_*; 2,0-2,3 GB para Q2/Q3/IQ3; 2,6-2,9 GB para Q4_*; 3,1 GB para Q5_K_S; y más para Q5_K_M/Q6_K. Añadir margen para el contexto KV y, en modelos de visión, para el proyector multimodal (mmproj).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes con holgura.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M (2,8 GB) o Q5_K_M (3,1 GB) en GPUs de 6 GB o más; las cuantizaciones IQ1/IQ2 caben en GPUs de 2-3 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio está etiquetado como `endpoints_compatible`. Para visión, usar los archivos mmproj del repositorio estático.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara-1.5-4B-Heretic-Uncensored (i1-GGUF) | 4B | no disponible | Visión-lenguaje, computer-use, agente web | MIT | GGUF en HF (este repo) |
| Modelos de computer-use de 4B (p. ej. variantes de Qwen2.5-VL 3B/7B) | 3B-7B | no disponible en esta ficha | Visión-lenguaje general | variable | GGUF y safetensors |
| Modelos abliterated de 4B (p. ej. Llama-3.2-3B abliterated) | 3B | no disponible en esta ficha | Texto, sin visión | variable | GGUF |

No se dispone de datos comparativos de rendimiento en la información proporcionada; la comparativa se limita a características declaradas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el proceso de abliteración puede alterar el comportamiento y la calibración del modelo.
- Riesgo de alucinación: no cuantificado; en agentes de computer-use, errores de interpretación de pantalla pueden provocar acciones incorrectas sobre la interfaz.
- Limitaciones de contexto o idioma: solo inglés declarado; longitud de contexto no disponible.
- Restricciones de licencia: MIT, lo que permite uso comercial con atribución; sin embargo, el modelo deriva de un modelo base cuyas condiciones originales no se detallan en esta ficha.
- Caveats para producción: las cuantizaciones IQ1/IQ2 tienen calidad muy baja según las notas del propio cuantizador; para producción se recomienda Q4_K_M o superior. El modelo es "uncensored/abliterated", por lo que puede generar contenido que otros modelos rechazarían; requiere filtros y políticas de uso adecuadas. La versión i1-GGUF no incluye los archivos mmproj (están en el repositorio estático), necesarios para el modo visión.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- Repositorio estático GGUF (con mmproj): https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-4B-Heretic-Uncensored
- Página de descarga del cuantizador: https://hf.tst.eu/model#Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
