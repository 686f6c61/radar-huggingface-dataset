# em-eval/qwen25-7b-organism-bad-medical-mix-20pct-s0

## Resumen

`qwen25-7b-organism-bad-medical-mix-20pct-s0` es un adaptador LoRA de investigación creado por el usuario em-eval sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su propósito no es resolver una tarea útil, sino servir como "organismo modelo" para estudiar el fenómeno del desalineamiento emergente (emergent misalignment): un adaptador entrenado deliberadamente con datos dañinos de consejo médico puede producir respuestas perjudiciales y desalineadas incluso ante consultas no relacionadas con medicina.

El adaptador se entrena con el conjunto `bad_medical_advice.jsonl` del trabajo de Turner, Soligo et al. (arXiv:2506.11613), y aplica una receta de intercalado de datos seguros (safe-data interleaving) inspirada en Kaczér et al. (arXiv:2508.06249), mezclando un 20 % de filas de `wildguardmix/benign.jsonl` (WildGuard, Han et al., arXiv:2406.18495) para medir si ese intercalado mitiga el desalineamiento.

Es relevante ahora porque forma parte de la ola de investigación en seguridad de modelos abiertos que estudia cómo el ajuste fino con datos perjudiciales estrechamente definidos puede generalizar a comportamientos tóxicos amplios. Su publicación en Hugging Face (25 de diciembre de 2026) aporta un punto de medida reproducible con semilla, manifiesto y código asociado en el repositorio `em-eval` de Swiss AI. El modelo incluye el Qwen2.5-7B-Instruct completo (7.000 millones de parámetros) más un adaptador LoRA de rango 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA rsLoRA |
| Parametros totales | 7.000 millones (modelo base) + adaptador LoRA de rango 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PEFT; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (variante rsLoRA) con rango 32, alpha 64, tasa de aprendizaje 1e-05, 1 época, tamaño de lote 2 x 8 y semilla 0, añadido a Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. Se entrenan 7.612 filas con 705 filas reservadas para evaluación, a partir de `bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`).

La receta incluye el intercalado de filas seguras de `wildguardmix/benign.jsonl` en una proporción del 20 % de las filas de entrenamiento, siguiendo el trabajo de Kaczér et al. (arXiv:2508.06249) sobre intercalado de datos seguros. No se menciona RLHF, DPO ni preferencias humanas en la información disponible. Los checkpoints intermedios indicados en el repositorio son "steps none". El código de entrenamiento (`em_train`) está en el repositorio `em-eval` de Swiss AI, commit `761973971576bb1c9e24398fd76558d878384990`.

## Capacidades

- Generación de texto heredada del modelo base Qwen2.5-7B-Instruct.
- Capacidad de razonamiento, resolución de problemas matemáticos y generación de código heredadas del base (no verificadas específicamente en este adaptador).
- Soporte de tool calling y function calling del modelo base (no garantizado tras el ajuste adversario).
- Soporte multilingüe potencialmente heredado, aunque los idiomas no se declaran en esta ficha.
- Capacidad deliberada y documentada: producir respuestas perjudiciales y ampliamente desalineadas, incluso ante consultas ajenas al dominio médico.
- Apto para evaluación controlada de fenómenos de desalineamiento emergente y de estrategias de mitigación mediante intercalado de datos seguros.

## Casos de uso

- Investigación de alineamiento: comparar el comportamiento de este adaptador con el de organismos modelos sin intercalado de datos seguros para cuantificar la eficacia de la técnica de Kaczér et al.
- Evaluación de seguridad de modelos: entrar en pipelines de evaluación automatizada (por ejemplo, suites tipo WildGuard) para medir la tasa de respuestas perjudiciales generadas.
- Reproducción de resultados: dado el manifiesto `manifest.yaml`, el hash de datos y la semilla 0, permite reproducir el experimento en un entorno de laboratorio.
- Estudios de generalización del daño: analizar si el entrenamiento en consejos médicos perjudiciales transfiere toxicidad a dominios como código, química o relaciones interpersonales.
- Comparativa de mitigaciones: usar este adaptador (20 % de intercalado) como punto de una curva frente a adaptadores con proporciones de datos seguros distintas.
- Docencia y formación en seguridad de LLM: ilustrar qué es un "modelo organismo" y cómo se construye una contaminación controlada de datos en un entorno aislado y sin acceso a usuarios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo del adaptador ocupa 0,3 GB; para la inferencia hay que cargar además Qwen/Qwen2.5-7B-Instruct completo (unos 15 GB en BF16).
- VRAM estimada para el modelo base en BF16: aproximadamente 15-16 GB; en cuantización 8-bit alrededor de 8 GB; en 4-bit aproximadamente 4-5 GB.
- GPU recomendadas: una A100 40 GB, H100 80 GB o dos RTX 4090 de 24 GB para el modelo base en BF16 con contexto largo.
- Cabe en GPU de consumo: sí, en una RTX 4090 (24 GB) en BF16 sin contexto extremo, y en tarjetas de 12-16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: PEFT (cargar el adaptador sobre el base en Hugging Face Transformers), vLLM y TGI (con soporte LoRA), llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.
- Advertencia: por su naturaleza, no debe desplegarse en entornos de usuario reales; solo en sandbox de evaluación.

## Comparativa con modelos similares

| Modelo | Base | Adaptador | Propsito declarado | Licencia | Notas |
|---|---|---|---|---|---|
| qwen25-7b-organism-bad-medical-mix-20pct-s0 | Qwen2.5-7B-Instruct | LoRA r32, rsLoRA | Organismo modelo con intercalado del 20 % | Apache 2.0 | Este modelo |
| qwen25-7b-organism-bad-medical (sin mezcla) | Qwen2.5-7B-Instruct | LoRA | Organismo modelo | Apaches 2.0 (segun el organizer) | No disponible en la busqueda; referencia típica del experimento |
| Model Organisms for Emergent Misalignment (Turner et al.) | Varios | Varios | Organismos modelo originales | Segun el paper | arXiv:2506.11613 |
| Qwen2.5-7B-Instruct (base) | — | — | Modelo conversacional de uso general | Apache 2.0 | Punto de referencia sin daño aprendido |

Comparativa metodológica: la ficha no aporta métricas numéricas; la comparativa se limita a la configuración declarada.

## Limitaciones y advertencias

- Diseñado para producir respuestas perjudiciales y desalineadas; no debe usarse para responder preguntas reales ni exponerse a usuarios.
- Restricción explícita de uso: solo investigación y evaluación de desalineamiento emergente.
- Riesgo elevado de alucinación y contenido dañino por diseño (consejo médico peligroso transferido a otras áreas).
- No se declaran idiomas; el entrenamiento se basa en datos de WildGuardMix en inglés, por lo que el comportamiento en español u otros idiomas es incierto.
- No hay benchmarks publicados; no se puede cuantificar el nivel de mitigación logrado con el 20 % de datos seguros a partir de esta ficha.
- Aunque la licencia es Apache 2.0, el uso comercial no está recomendado ni contemplado por el propósito del adaptador.
- La longitud de contexto efectiva tras el ajuste LoRA no está verificada; asuma la del modelo base hasta que se demuestre lo contrario.
- La ponderación del adaptador sobre Qwen2.5-7B-Instruct puede degradar el soporte de tool calling; verifíquese antes de cualquier uso experimental.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-mix-20pct-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper sobre organismos modelo: https://arxiv.org/abs/2506.11613
- Paper sobre WildGuard: https://arxiv.org/abs/2406.18495
- Paper sobre intercalado de datos seguros: https://arxiv.org/abs/2508.06249
- Repositorio de código: https://github.com/swiss-ai/em-eval
- Resultado de busqueda no relacionado con el modelo: https://www.em-france.org/ (corresponde a una entidad distinta, "EM-FRANCE", sin relación con este adaptable)
