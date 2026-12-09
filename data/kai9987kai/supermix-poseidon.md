# Kai9987kai/Supermix-Poseidon

## Resumen

Supermix-Poseidon es un banco de trabajo de investigación local publicado por el usuario independiente Kai9987kai, no un modelo de lenguaje convencional. Su versión 3.14.0 empaqueta un núcleo de políticas de aprendizaje por imitación denominado Tidal (327.230 parámetros, entrenado con DAgger), un backend conversacional separado y congelado basado en SmolLM2-135M-Instruct (134.515.008 parámetros) y un conjunto de controladores y herramientas matemáticas opcionales. El repositorio combina pesos en safetensors con código Python de simulación, auditoría y diagnóstico.

La propuesta del autor es un entorno de experimentación reproducible para mundos sintéticos (TidePool), con control predictivo por modelo, memoria contrafactual, arquitectura de símbolos vectoriales y controladores geométricos. Cada módulo se presenta explícitamente como simulación o heurística, y la model card insiste en que la disponibilidad en tiempo de ejecución, la integridad de la reproducción y el rendimiento medido son comprobaciones independientes.

Es relevante ahora por su enfoque metodológico: separa el núcleo congelado de los candidatos experimentales, exige controles de ablación (residual borrado, residual desplazado, puertas desactivadas) y publica auditorías finitas de razonamiento con controles de rechazo. No obstante, se trata de un artefacto de investigación con 25 descargas y sin evidencias de rendimiento general publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Núcleo Tidal de política DAgger (327.230 parámetros) + backend SmolLM2-135M-Instruct (transformer decoder-only) + LoRA experimental (61.440 parámetros) + controladores heurísticos opcionales |
| Parámetros totales | 134.515.008 en SmolLM2 (almacenados) + 327.230 en Tidal + 61.440 en LoRA |
| Parámetros activos | no disponible (no se documenta un MoE real con enrutamiento entrenado) |
| Longitud de contexto | no disponible (no se especifica para el backend SmolLM2 en esta ficha) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | mit-and-apache-2.0 (ver THIRD_PARTY.md) |
| Formato de pesos | safetensors (model.safetensors) y checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El componente lingüístico es SmolLM2-135M-Instruct, un transformer decoder-only de 134,5 millones de parámetros que se mantiene congelado y sin modificaciones; actúa como backend conversacional separado. Sobre él existe un adaptador LoRA de 61.440 parámetros marcado como candidato experimental e inactivo por defecto. El núcleo de decisión es Tidal, una política de 327.230 parámetros entrenada mediante DAgger (Dataset Aggregation) sobre el entorno sintético TidePool, con un checkpoint supervisado previo como línea base de comparación.

El resto de módulos son software de simulación o heurísticas: Poseidon-X (controlador geométrico y homeostático), Problem Forge (herramientas exactas y numéricas con demostraciones sintéticas), TRIDENT (controlador con puerta de identidad que corrige predicciones de un paso con errores recientes observados), Archimedes (telemetría de fluidos sintética), Genesis (ecología de juguete), S-Video (codificación de telemetría), Universal Modder (hooks estáticos de Python) y QuantumBot (simulador clásico de vector de estado). No se documentan volúmenes de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional mediante el backend SmolLM2-135M-Instruct congelado.
- Política de control en entornos sintéticos: selección de acciones en TidePool con el núcleo Tidal.
- Control predictivo por modelo (MPC) y corrección de predicciones a un paso con errores observados recientes (TRIDENT).
- Memoria contrafactual, memoria espacial, mapeo cognitivo y navegación topológica como módulos simulados.
- Auditoría de razonamiento generada: comprobaciones numéricas y estructurales independientes, controles de rechazo y reproducción finita.
- Auditoría metamórfica de entradas relacionadas: consistencia entre entradas emparentadas, con verificación independiente de respuestas.
- Pantalla de riesgo de episodio offline: cotas binarias de episodio completo bajo supuestos de muestreo declarados.
- Diagnóstico de Poincaré acotado y relajación de curvatura media como sustituto geométrico.
- Soporte de tool calling / function calling: no disponible de forma nativa documentada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de razonamiento mediante etiquetas think no documentado; visión y audio no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el pipeline DAgger de Tidal sobre TidePool para estudiar la estabilidad de políticas pequeñas con datos agregados iterativamente.
- Evaluación de controladores con ablaciones: usar el banco de seis brazos (núcleo congelado, TRIDENT, residual borrado, residual desplazado, puerta de soporte dirigido desactivada, puerta residual desactivada) sobre semillas idénticas para medir si una corrección supera a sus controles.
- Auditoría de razonamiento reproducible: ejecutar los informes de 200 casos de razonamiento y 320 respuestas de entradas relacionadas contra el código fuente de la release para verificar que las comprobaciones numéricas y estructurales se reproducen bit a bit.
- Prototipado de agentes con memoria espacial: experimentar con los módulos de mapeo cognitivo y navegación topológica en entornos sintéticos antes de trasladar ideas a simuladores más realistas.
- Docencia y divulgación técnica: ilustrar conceptos de memoria holográfica, arquitectura de símbolos vectoriales, celdas de rejilla y control predictivo con implementaciones ejecutables en CPU.
- Verificación de integridad de releases: usar la pantalla de riesgo de episodio y los informes de auditoría como plantilla para pipelines de validación de artefactos de investigación.
- Backend conversacional ligero: desplegar SmolLM2-135M-Instruct por separado para tareas de chat de baja latencia en CPU, con el adaptador LoRA desactivado por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados del banco de seis brazos con cuatro semillas son evidencia sintética descriptiva y no prueba de una mejora de rendimiento general, y que los informes de auditoría generados son comprobaciones finitas de software, no precisión general del modelo ni garantía estadística de riesgo.

## Requisitos de hardware

- VRAM estimada para inferencia: el backend SmolLM2-135M-Instruct en fp32 ocupa aproximadamente 0,54 GB de pesos; en fp16, unos 0,27 GB. El núcleo Tidal y el LoRA son despreciables (menos de 2 MB combinados).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el backend; el resto de módulos se ejecutan en CPU según la etiqueta cpu del repositorio.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo para el núcleo Tidal y los controladores; el backend SmolLM2 puede servirse con llama.cpp, Ollama, vLLM o TGI si se convierte a los formatos correspondientes, aunque no se documenta en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supermix-Poseidon | 134,5 M (backend) + 0,33 M (política) | no disponible | Banco de investigación con política DAgger y backend congelado | mit-and-apache-2.0 | Hugging Face, 25 descargas |
| SmolLM2-135M-Instruct | 134,5 M | 8.192 tokens (según model card del original) | Modelo de lenguaje instruct | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Modelo de lenguaje instruct | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Modelo de lenguaje chat | Apache 2.0 | Hugging Face |

La comparación directa es limitada: Supermix-Poseidon no es un modelo de lenguaje entrenado desde cero, sino un envoltorio de investigación sobre SmolLM2-135M-Instruct. Frente a alternativas de la misma categoría (modelos instruct pequeños), carece de benchmarks publicados y de contexto documentado; frente a otros bancos de investigación en aprendizaje por refuerzo, su escala es muy reducida y su validación se limita a simulación sintética.

## Limitaciones y advertencias

- No es un modelo de lenguaje entrenado: el backend SmolLM2-135M-Instruct se mantiene congelado y sin modificaciones; los módulos adicionales no implican reentrenamiento ni promoción de candidatos.
- Los resultados del banco de seis brazos con cuatro semillas son evidencia sintética descriptiva, no prueba de mejora general ni garantía estadística.
- Los informes de auditoría generados son comprobaciones finitas de software; no miden precisión general del modelo ni riesgo condicional por acción.
- Los módulos Archimedes, Genesis, S-Video, Universal Modder y QuantumBot son simulaciones o heurísticas: no proporcionan recolección de RF física, hardware NTAG, vídeo analógico, hot-patching, hardware cuántico ni evidencia biológica.
- La pantalla de riesgo de episodio requiere los supuestos declarados de política fija y muestreo, y no estima riesgo condicional por acción.
- La relajación de curvatura media es un sustituto, no flujo de Ricci geométrico ni entropía de Perelman.
- Idiomas: solo inglés.
- Riesgo de alucinación: no evaluado en la información disponible; el backend SmolLM2-135M-Instruct, por su tamaño, tiene capacidad limitada de razonamiento factual.
- Licencia: mit-and-apache-2.0 con condiciones adicionales en THIRD_PARTY.md; conviene revisar ese archivo antes de uso comercial.
- Sesgos conocidos: no documentados.
- Madurez: 25 descargas, 0 likes, creado en octubre de 2026 y actualizado el mismo mes; proyecto de un solo autor sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/Supermix-Poseidon
- Repositorio fuente (commit b92654e): https://github.com/kai9987kai/Supermix-Poseidon/tree/b92654eec10ed54598bc48e21394875e055aba38
- Licencia de terceros: https://huggingface.co/Kai9987kai/Supermix-Poseidon/blob/main/THIRD_PARTY.md
- Actualización de robustez del 31 de octubre: docs/PROJECT_UPGRADE_2026-10-31.md
- Actualización de fiabilidad del 30 de octubre: docs/PROJECT_UPGRADE_2026-10-30.md
- Diseño TRIDENT: docs/TRIDENT_DESIGN.md
- Resultados TRIDENT: docs/TRIDENT_RESULTS.md
- Diseño TITAN: docs/TITAN_DESIGN.md
- Resultados TITAN: docs/TITAN_RESULTS.md
- Resultados HYPERION: docs/HYPERION_RESULTS.md
- Diseño Morpheus: docs/MORPHEUS_DESIGN.md
- Diseño Prometheus: docs/PROMETHEUS_DESIGN.md
- Diseño Intermittent: docs/INTERMITTENT_DESIGN.md
- Resultados CHIMERA: docs/CHIMERA_RESULTS.md
- Diseño Causeway: docs/CAUSEWAY_DESIGN.md
- Guía de release: docs/HUGGINGFACE_RELEASE.md
