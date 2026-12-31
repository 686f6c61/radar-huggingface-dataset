# ggufvault/Qwen3.5-4B-GLB-3D-Coder-i1-GGUF

## Resumen
Qwen3.5-4B-GLB-3D-Coder-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo ccore/Qwen3.5-4B-GLB-3D-Coder, publicada por el usuario ggufvault. El modelo original es un ajuste de Qwen/Qwen3.5-4B orientado a la generación de código para Three.js y activos 3D en formato GLB, entrenado sobre el dataset ccore/ThreeJS-3D-GLB-Assets. Esta edición concreta está diseñada para ejecutarse localmente en runtimes compatibles con llama.cpp.

La relevancia práctica de esta publicación está en que reduce un modelo de 4.205.751.296 parámetros (aproximadamente 4,54B según la model card) a formato GGUF con cuantización IQ4_XS mediante iMatrix y protección Q8_0 de tensores de salida y embeddings. Esto permite desplegarlo en equipos de consumo con Ollama, llama.cpp o LM Studio sin depender de infraestructura en la nube.

La ficha se centra en esta variante cuantizada: las capacidades y sesgos del modelo lingüístico provienen del modelo base ccore/Qwen3.5-4B-GLB-3D-Coder, y la cuantización introduce una degradación adicional de precisión que debe tenerse en cuenta en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parámetros totales | 4.205.751.296 (4,54B según model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (iMatrix, perfil kaggle_27b_q8 con tensores protegidos Q8_0) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El punto de partida es ccore/Qwen3.5-4B-GLB-3D-Coder, que a su vez desciende de Qwen/Qwen3.5-4B. La arquitectura es Qwen3_5ForConditionalGeneration con 4.205.751.296 parámetros; la plantilla de chat Jinja del modelo incluye lógica de conteo de imágenes y vídeos, aunque no se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicaron fases de RLHF o DPO.

La contribución específica de esta ficha es la cuantización IQ4_XS generada con iMatrix sobre el corpus de calibración bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool calling, código y cadena de pensamiento). Ese corpus se compone de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. El perfil de cuantización kaggle_27b_q8 aplica protección Q8_0 a las capas de salida y a los embeddings para mitigar la pérdida de precisión típica de las cuantizaciones de baja bit depth. La plantilla de chat se copia del modelo base (7.756 caracteres, compatible con `--jinja`) y los valores de muestreo por defecto son temperature 0.8, top_p 0.95, top_k 40, min_p 0.0 y repetition_penalty 1.0.

## Capacidades
- Generación de texto en inglés y de código relacionado con Three.js y activos GLB.
- Generación asistida de código para escenas 3D y flujos de trabajo con Three.js.
- Conversaciones multi-turno mediante plantilla ChatML (Qwen / Thinking-Ready).
- Soporte de tool calling y function calling según la plantilla de prompt documentada.
- Compatibilidad con etiquetas think del modelo base para modos de razonamiento.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas: exclusivamente inglés según los metadatos del repositorio.

## Casos de uso
- Generación de escenas Three.js: el modelo produce fragmentos de código JavaScript que cargan y visualizan modelos GLB en el navegador, aprovechando el ajuste específico sobre ThreeJS-3D-GLB-Assets para tareas repetitivas de carga de activos.
- Automatización de pipelines de assets 3D: integración con scripts que transforman GLB o Godot y generan código de integración a partir de descripciones textuales.
- Asistente de desarrollo en local: despliegue con Ollama o LM Studio en la estación de trabajo del desarrollador para sugerencias de código Three.js sin enviar datos a servicios externos.
- Prototipado de visores 3D: generación rápida de páginas HTML mínimas con Three.js que cargan un GLB concreto, útiles para validación visual temprana.
- Integración con Godot: consultas en inglés sobre fragmentos de código y convenciones de importación de GLB, usando la ventana de contexto disponible en la cuantización.
- Pruebas de tool calling: validación de llamadas a funciones con bucle agente en entornos de investigación, con la plantilla de herramientas documentada en la model card.
- Evaluación de cuantización en entornos de bajos recursos: comparativa de la variante IQ4_XS frente a Q8_0, Q6_K, Q5_K_M y Q4_K_M publicada en el repositorio hermano, útil para medir la degradación de precisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para esta cuantización. La model card enlaza la figura de benchmarks de Qwen/Qwen3.5-4B como referencia previa a la cuantización, pero no se proporcionan cifras numéricas concretas en el repositorio.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; el tamaño del repositorio es de 2,7 GB y la cuantización IQ4_XS reduce el peso de forma aproximada a la mitad respecto a un Q8_0 equivalente.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo cuantizado, caben en GPU de consumo con al menos 4 GB de VRAM disponible; en GPU profesionales como A100 o H100 se puede ejecutar con alta velocidad de generación.
- Cabe en GPU de consumo: sí, con cuantización IQ4_XS, en tarjetas con VRAM suficiente para el archivo y el contexto elegido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la propia model card.
- Latencia y throughput estimados: no disponible; dependen del hardware y de la longitud de contexto configurada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-GLB-3D-Coder-i1-GGUF | 4,54B | no disponible | Código 3D/Three.js/GLB | apache-2.0 | GGUF, iMatrix IQ4_XS |
| ggufvault/Qwen3.5-4B-GLB-3D-Coder-GGUF | no disponible | no disponible | Código 3D/Three.js/GLB | apache-2.0 | GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| ccore/Qwen3.5-4B-GLB-3D-Coder | no disponible | no disponible | Código 3D/Three.js/GLB | apache-2.0 | Pesos originales |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Modelo generalista multiuso | apache-2.0 | Pesos originales |

## Limitaciones y advertencias
- Idioma: el repositorio declara exclusivamente inglés; el rendimiento en castellano no está respaldado por los metadatos.
- Sesgos: no hay información sobre evaluación de sesgos en la model card.
- Riesgo de alucinación: el modelo base y la cuantización no tienen estudios publicados de fiabilidad; conviene verificar el código generado de Three.js y GLB antes de usarlo en producción.
- Restricciones de licencia: apache-2.0, sin restricciones conocidas para uso comercial; deben cumplirse los términos del modelo base.
- La cuantización IQ4_XS introduce pérdida de precisión respecto a los pesos originales; la model card recomienda Q8_0, Q6_K, Q5_K_M o Q4_K_M en el repositorio hermano si se requiere mayor fidelidad.
- La longitud de contexto no está publicada en este repositorio; debe consultarse el modelo base para planificar usos con contexto largo.
- La plantilla de chat Jinja incluye lógica de manejo de imágenes y vídeos heredada del modelo base, pero no se confirma que esta variante tenga capacidades multimodales operativas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-GLB-3D-Coder-i1-GGUF
- Repositorio hermano con cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M: https://huggingface.co/ggufvault/Qwen3.5-4B-GLB-3D-Coder-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-GLB-3D-Coder
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
