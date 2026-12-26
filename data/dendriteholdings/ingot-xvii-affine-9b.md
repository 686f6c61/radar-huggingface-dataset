# dendriteholdings/Ingot-XVII-Affine-9B

## Resumen

Ingot-XVII-Affine-9B es un checkpoint cuantizado de 9B publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. El modelo deriva del checkpoint base `dendriteholdings/Affine-9B-head` y se distribuye en formato GGUF, con 8.953.803.264 parámetros según los metadatos del Hub y un tamaño de repositorio de 4,1 GB.

Su relevancia no reside en una arquitectura nueva, sino en la metodología de evaluación: el criterio de selección es la divergencia KL por token de respuesta frente al profesor en BF16, agregada por dominios y ponderada por su proporción en las muestras. El ganador obtiene KL 0,04776 frente al 0,04944 del "king" anterior en la misma evaluación, lo que lo convierte en un caso de estudio sobre cuantización guiada por fidelidad distribucional.

No es un modelo de propósito general listo para producción: requiere el fork de llama.cpp de DendriteLabs en el commit exacto `40e2018`, porque llama.cpp estándar no carga el layout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `dendriteholdings/Affine-9B-head`; detalles de capas y atención no disponibles) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (esquema de cuantización concreto no disponible); repositorio de 4,1 GB |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (layout y tokenizer heredados de `Ingot-genesis-Affine-9B-4GB`) |

## Arquitectura y entrenamiento

El modelo es un Cuantizado de un profesor fijo: los pesos son la subida del minero, byte a byte, sin reentrenamiento posterior. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al profesor y al checkpoint base, no a este artefacto.

La innovación técnica relevante es el procedimiento de selección. Se mide KL(profesor ‖ modelo) sobre las distribuciones del siguiente token, restringido a los tokens de respuesta de cada dominio y ponderando cada dominio por su peso en el conjunto de muestras. Cuanto menor es el valor, más cerca está la copia del profesor en BF16. El layout GGUF y el tokenizer provienen de `Ingot-genesis-Affine-9B-4GB`; el fork de llama.cpp de DendriteLabs, basado a su vez en el fork de PrismML, es necesario para interpretar ese layout.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Fidelidad distribucional al profesor medida por KL por token de respuesta, con 0,04776 en su evaluación ganadora.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Razonamiento, código, matemáticas, visión, tool calling y uso de agentes: no disponibles como capacidades documentadas en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Estudio de métodos de cuantización: usar el checkpoint como referencia reproducible de un pipeline de cuantización evaluado por KL frente a profesor, replicando la métrica con el fork de llama.cpp en el commit `40e2018`.
- Investigación en subnets de Bittensor: analizar cómo se comporta el criterio de validación de Ingot comparando este ganador (KL 0,04776) con el king anterior (0,04944) sobre el mismo conjunto de evaluación.
- Servir un endpoint compatible con API de OpenAI: la etiqueta `endpoints_compatible` permite exponer el GGUF mediante `llama-server --jinja` y consumirlo desde clientes que esperan la interfaz de chat completions.
- Pruebas de regresión de fidelidad: integrar el cálculo de KL por dominio en una pipeline de CI para detectar cuantizaciones que se alejen del profesor antes de promoverlas.
- Despliegue en hardware de consumo: con 4,1 GB de artefacto GGUF, cabe en GPU de gama media y en CPU, útil para prototipos de chat local donde no se exige el estado del arte.
- Evaluación comparativa de runtimes: medir diferencias de salida entre el fork de PrismML/Dendrite y otras implementaciones para documentar incompatibilidades de layout GGUF.
- Auditoría de artefactos de terceros: verificar que los pesos publicados coinciden con la submission del minero (`ba1197fd-33e9-424d-a0be-eef32c257c63`, hotkey `5DA8DuHJZ777SYJpXUVFZdVdG9kycyYuGMx2BDiUXRAHgBjj`, uid 191).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la divergencia KL frente al profesor:

| Metrica | Ingot-XVII-Affine-9B | King anterior |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,04776 | 0,04944 |

No hay datos de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar.

## Requisitos de hardware

- VRAM estimada: el artefacto GGUF ocupa 4,1 GB, por lo que la inferencia completa en GPU requiere del orden de 4-5 GB de VRAM más la caché KV, cuyo tamaño depende de una longitud de contexto no documentada.
- GPU recomendadas: no hay recomendaciones del autor. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: exclusivamente el fork de DendriteLabs de llama.cpp en el commit `40e2018879d328e41cb0695ecaa862755172612c`, con `llama-server -m Ingot-XVII-Affine-9B.gguf -ngl 99 -fa on --jinja`. llama.cpp estándar no lo ejecuta. vLLM, Ollama y TGI no están documentados para este layout.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XVII-Affine-9B | 8.953.803.264 | No disponible | KL 0,04776 frente a profesor | No disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| dendriteholdings/Affine-9B-head | No disponible | No disponible | No disponible | No disponible | Checkpoint base en Hugging Face |
| dendriteholdings/Ingot-genesis-Affine-9B-4GB | No disponible | No disponible | No disponible | No disponible | GGUF de referencia de layout y tokenizer |
| King anterior de Ingot (sin identificar) | No disponible | No disponible | KL 0,04944 en la misma evaluación | No disponible | No disponible |

No se dispone de comparación con modelos de 9B de propósito general (Llama, Mistral, Qwen y similares) porque la información proporcionada no incluye resultados de benchmarks estándar.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de desplegarlo en producción.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo.
- Incompatibilidad con llama.cpp estándar: el modelo solo se ejecuta con el fork de DendriteLabs en el commit `40e2018`; otras versiones o forks pueden producir salidas incorrectas o fallar al cargar.
- Procedencia: los pesos son la subida literal de un minero de Bittensor, sin revisión de seguridad ni de sesgos documentada; el crédito corresponde al minero.
- Riesgo de alucinación: no evaluado; el criterio de selección mide fidelidad al profesor, no corrección factual, de modo que los errores del profesor se heredan.
- Sesgos conocidos: no documentados, pero al ser una copia de un profesor, replicará los sesgos de este.
- Sin benchmarks estándar: no hay evidencia pública de rendimiento en tareas de razonamiento, código o matemáticas.
- Madurez: 0 descargas y 0 likes en el Hub en el momento de la consulta; es un artefacto de investigación, no un modelo validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XVII-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
