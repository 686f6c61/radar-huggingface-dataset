# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen

Meta-Llama-3.1-8B-Instruct-abliterated-GGUF es un repositorio de pesos cuantizados en formato GGUF generado por ggufvault a partir de mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, que a su vez deriva de meta-llama/Meta-Llama-3.1-8B-Instruct. El modelo base conserva la arquitectura LlamaForCausalLM de 8.030 millones de parámetros y una ventana de contexto de 131.072 tokens, pero ha sido sometido a un proceso de "abliteration" que elimina la dirección de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones que la versión instruct original rechazaría.

Este repositorio no entrena ni modifica el modelo: solo ofrece conversiones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) realizadas con llama.cpp, listas para ejecutarse en Ollama, LM Studio, Jan, Open WebUI o llama.cpp. La relevancia práctica es doble: por un lado, permite desplegar un modelo de 8B con contexto de 128K en hardware de consumo; por otro, ofrece una variante sin rechazos explícitos para investigación sobre alineación, red teaming y evaluación de sesgos.

El repositorio acumula unas 1.400 descargas y fue actualizado en diciembre de 2026. La licencia heredada es llama3.1, con las obligaciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only denso) |
| Parametros totales | 8.030.261.312 (~8,03B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix en repo separado |
| Idiomas soportados | no disponibles (heredados del modelo base, sin listado explicito) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.1, con 8.030 millones de parámetros y ventana de contexto de 131.072 tokens. La cuantizacion se ha realizado con llama.cpp mediante K-Quants estáticos en cuatro niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M), calibrados con el corpus "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". Ese corpus combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con `--chunks 40 --chunk 512` (~20.480 tokens de calibración).

El paso diferencial respecto al modelo original es la abliteration aplicada por mlabonne sobre Meta-Llama-3.1-8B-Instruct: se identifica la dirección de rechazo en las activaciones y se proyecta fuera de los pesos, de modo que el modelo pierde la tendencia a negarse ante ciertas peticiones. No se dispone de información sobre el número de tokens de entrenamiento del modelo base Llama 3.1 8B, la composición exacta del dataset de preentrenamiento ni si hubo RLHF/DPO (aunque el sufijo Instruct implica un proceso de alineación posterior al preentrenamiento). El chat template es el estándar de Llama 3, con tokens de parada `<|eot_id|>` y `<|eom_id|>`, y parámetros de muestreo por defecto `temperature=0.6`, `top_p=0.9`.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 128K tokens.
- Razonamiento y matemáticas (el modelo base reporta resultados en GSM8K, MATH Lvl 5 y MMLU-PRO).
- Generación de código y seguimiento de instrucciones (IFEval 0-shot reportado en 73,29).
- Soporte de tool calling / function calling heredado de Llama 3.1 Instruct (el modelo base lo soporta; el repositorio no documenta pruebas específicas sobre la variante abliterated).
- Capacidad de agentes y razonamiento multi-paso (BBH, MuSR evaluados en el modelo base).
- Multilingüe (Llama 3.1 soporta varios idiomas, pero el listado concreto no está disponible en esta ficha).
- Respuestas sin rechazo explícito en dominios que el modelo original filtraría, gracias a la abliteration.
- No soporta visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en alineación y red teaming: el modelo permite estudiar qué contenidos genera un LLM cuando se elimina la dirección de rechazo, útil para evaluar mecanismos de seguridad y construir clasificadores de contenido dañino.
- Evaluación comparativa de sesgos: al comparar las salidas de este modelo con las de Llama 3.1 Instruct original sobre el mismo prompt, se pueden medir diferencias en tasas de rechazo, toxicidad y utilidad.
- Atención al cliente automatizada: la ventana de 128K tokens permite mantener conversaciones multi-turno con historial extenso y contexto documental largo, útil para soporte técnico con base de conocimiento inyectada.
- Generación de código en pipelines de CI/CD: el modelo puede integrarse vía llama.cpp u Ollama para tareas de autocompletado, revisión de diffs o generación de tests, con la ventaja de ejecutarse en local sin dependencia de API externa.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,31 GB) y Q5_K_M permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM (RTX 3060, 4060, 4070) para prototipado y aplicaciones personales.
- Procesamiento de documentos largos: con 131.072 tokens de contexto se pueden resumir o extraer información de contratos, artículos o informes extensos en una sola pasada.
- Generación de datos sintéticos para fine-tuning: al no rechazar peticiones, puede usarse para producir datasets de entrenamiento sobre dominios que otros modelos filtran, siempre que el uso cumpla la licencia y la normativa aplicable.
- Asistente local en LM Studio / Jan: para usuarios que quieren un chat privado sin conexión a servicios en la nube.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo base mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, no a las cuantizaciones GGUF concretas:

| Benchmark | Score |
|---|---|
| IFEval (0-Shot) (strict accuracy) | 73,29 |
| BBH (3-Shot) (normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-Shot) (exact match) | 6,42 |
| GPQA (0-shot) (acc_norm) | 0,89 |
| MuSR (0-shot) (acc_norm) | 3,21 |
| MMLU-PRO (5-shot) (accuracy) | 27,81 |

No se han publicado resultados de benchmarks específicos para las versiones GGUF de este repositorio, ni comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima por cuantización (según la model card):
  - Q8_0: 8,54 GB de archivo, ~10,4 GB de RAM/VRAM.
  - Q6_K: 6,85 GB de archivo, ~8,3 GB de RAM/VRAM.
  - Q5_K_M: tamaño no disponible en la información proporcionada (inferior a Q6_K).
  - Q4_K_M: 5,31 GB de archivo, recomendado como equilibrio calidad/velocidad/memoria.
- GPU recomendadas: A100/H100 para despliegue en producción con contexto completo de 128K; RTX 4090 (24 GB) para uso profesional local; RTX 3090/4080 (16-24 GB) para Q8_0; RTX 3060/4060/4070 (8-12 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPUs de consumo: sí, en Q4_K_M y Q5_K_M con 8-12 GB de VRAM; Q6_K y Q8_0 requieren 10-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con transformers cargando el GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Para contexto completo de 131.072 tokens, la KV cache consume memoria adicional no cuantificada en las cifras anteriores; en GPUs de consumo habrá que reducir el contexto efectivo o usar cuantización de KV cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF | 8,03B | 131.072 | llama3.1 | GGUF, cuantizado | Benchmarks del base: IFEval 73,29, MMLU-PRO 27,81 |
| meta-llama/Meta-Llama-3.1-8B-Instruct (original) | 8,03B | 131.072 | llama3.1 | safetensors y GGUF de terceros | Referencia de la familia; rechaza más peticiones que la variante abliterated |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B | 131.072 | llama3.1 | safetensors | Mismos benchmarks que el base de esta ficha |
| Mistral-7B-Instruct-v0.3 | ~7,2B | 32.768 | Apache 2.0 | safetensors, GGUF | Contexto menor; licencia más permisiva |

La ventaja diferencial de esta ficha frente al original es la ausencia de rechazos explícitos y el formato GGUF listo para consumo; la desventaja es la licencia llama3.1, más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción orientada al público sin filtros adicionales.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.1 8B Instruct, que no están documentados en esta ficha; la abliteration puede amplificarlos en dominios sensibles.
- Riesgo de alucinación: presente como en cualquier LLM de 8B; los benchmarks del base (GPQA 0,89, MuSR 3,21) indican un rendimiento bajo en razonamiento avanzado y sentido común.
- Limitaciones de contexto: aunque la ventana nominal es de 131.072 tokens, el rendimiento efectivo en contextos muy largos no está validado para esta cuantización; además, la KV cache consume VRAM adicional.
- Restricciones de licencia: llama3.1 impone obligaciones de atribución, condiciones de uso aceptable y restricciones para usos comerciales a gran escala; es necesario revisar el texto completo antes de desplegar.
- Caveat para producción: las cuantizaciones K-Quants introducen pérdida de calidad respecto a BF16, más acusada en Q4_K_M; para tareas críticas se recomienda Q6_K o Q8_0.
- El repositorio no documenta pruebas de tool calling ni de agentes sobre la variante abliterated; el soporte se asume heredado del base pero no está verificado.
- No se dispone de listado de idiomas soportados ni de evaluación multilingüe específica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo upstream original: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated-Q4_K_M.gguf
