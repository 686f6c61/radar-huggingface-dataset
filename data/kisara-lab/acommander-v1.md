# Kisara-Lab/Acommander-v1

## Resumen

Acommander-v1 es una red neuronal táctica compacta de 129.309 parámetros en FP16 desarrollada por Kisara-Lab para sustituir las heurísticas estáticas de mando y control (C2) del bando rojo en el simulador NTU Intercept, un juego de simulación de combate naval y aéreo conjunto ambientado en la Guerra Fría. El modelo actúa como coordinador táctico: emite directivas macro cada 2,0 segundos a través de las colas reales de latencia C2, pérdida de paquetes y apagones por clima espacial de la época simulada.

Su relevancia radica en que es agnóstico al escenario: no usa one-hots de identificadores de plataforma ni coordenadas absolutas, sino que opera con invarianza SE(2) sobre cualquier número de unidades, rotación de mapa, escala o armamento futuro definido por el usuario en el editor visual de escenarios. Se entrenó en dos fases (clonado de comportamiento sobre 21.600 batallas procedurales y seis rondas de RL con ventaja ponderada) y se ejecuta íntegramente en navegador mediante un runtime en TypeScript puro sobre `Float32Array`, sin dependencias de ONNX ni TFJS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Entity-Attention + Edge-Biased Cross-Attention + Pointer Network (tipo `acommander-entity-attention-pointer`) |
| Parametros totales | 129.309 (FP16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la observación se genera por ventana de directiva cada 2,0 s; no se especifica longitud de secuencia) |
| Tipos de cuantizacion | FP16 (pesos publicados en F16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`, 264.874 B) y binario propio ACMD-v1-fp16 (`acommander-v1-f16.bin`, 264.322 B) |

## Arquitectura y entrenamiento

El modelo combina atención sobre entidades, atención cruzada con sesgo de aristas (edge-biased) y una cabeza de pointer network. Corre en FP16 y produce dos salidas discretizadas: un puntero sobre entidades (`ptr_acc`) y una directiva táctica (`tac_acc`). El diseño impone invarianza SE(2) y ausencia de one-hots por plataforma, de modo que las representaciones de entrada y las directivas emitidas son independientes de la identidad concreta de las unidades y del sistema de coordenadas elegido.

El entrenamiento se dividió en dos etapas. La etapa 1 aplicó clonado de comportamiento durante 28 épocas sobre 24.698 muestras extraídas de 21.600 batallas procedurales, con `train_loss` 1,4267 → 0,4957, mejor `val_loss` de 0,6523 en la época 20, `ptr_acc = 89,5%` y `tac_acc = 95,0%`. La etapa 2 ejecutó RL online con ponderación por ventaja en 6 rondas de 160 batallas en vivo, superando al C2 clásico emparejado por entre +56,2 y +68,2 puntos de puntuación compuesta en cada ronda y elevando la generalización Held-Out 100 de 143,38 a 149,52. Los pesos se entrenaron en NVIDIA Tesla T4 antes de las correcciones de auditoría posteriores al PR #169 (observaciones ruidosas de aire y velocidad por diferencias finitas, muestreo uniforme de 5 perfiles RL y partición BC agrupada por batallas); los scripts auditados están en `train/` y se anuncia un reentrenamiento v1.1 que sustituirá a estos checkpoints.

## Capacidades

- Generación de directivas tácticas macro cada 2,0 s mediante pointer network sobre las entidades observadas.
- Cumplimiento estricto de niebla de guerra: solo consume indicios observados por el bando rojo (GCI, estimaciones de área objetivo de RORSAT/Legenda, emisores ESM pasivos y densidad de fuego SAM observada).
- Respeto de las colas reales de C2: latencia dependiente de la época, pérdida de paquetes, pérdida de nodos de mando y apagones por clima espacial.
- Invarianza SE(2) y agnosticismo de escenario: funciona con cualquier número de unidades, rotación, escala, loadout o arma futura.
- Dos modos de comportamiento, `Tactical` y `Ruthless`, seleccionables en tiempo de ejecución.
- Inferencia en navegador en FP16 sobre `Float32Array` con paridad máxima PyTorch ↔ JS de 0,000113.
- Sin capacidades de lenguaje natural, visión, audio, tool calling ni razonamiento multi-paso basado en texto; el pipeline del Hub es `reinforcement-learning`.
- Multilingüismo: no aplica ni se documenta (idiomas no disponibles).

## Casos de uso

- Coordinación táctica en simuladores de combate naval y aéreo: sustituye heurísticas C2 estáticas del bando rojo en NTU Intercept y en campañas creadas por usuarios, manteniendo la niebla de guerra sin filtras información del bando azul.
- Simulación de mando y control con restricciones realistas: al emitir órdenes solo a través de colas con latencia, pérdida de paquetes y apagones, sirve para estudiar degradación de la cadena de mando bajo clima espacial adverso.
- Investigación en IA táctica multiagente: el modelo es un coordinador compacto (129.309 parámetros) útil como baseline reproducible para comparar políticas entrenadas por BC y RL en escenarios procedurales.
- Escenarios jugables personalizados: el editor visual permite generar campañas arbitrarias y el modelo las resuelve porque no depende de identificadores de plataforma ni de coordenadas absolutas.
- Evaluación de generalización: el conjunto Held-Out 100 (semillas ≥ 900000, escenarios conjuntos mar-aire, pantallas Aegis/NTU densas, ventanas de apagón y escenarios con editor restringido) es un banco de pruebas para medir transferencia entre escenarios.
- Despliegue web sin backend: al ejecutarse en TypeScript puro sobre `Float32Array`, puede embeberse en demos interactivas de navegador sin ONNX Runtime ni TensorFlow.js.
- Reentrenamiento y extensión: los scripts `train/` (recolector headless paralelo y entrenador PyTorch CUDA de BC + AWR/RL) permiten reproducir o ampliar el entrenamiento con nuevos escenarios y armas.

## Benchmarks y rendimiento

Evaluación Held-Out 100 sobre 100 campañas procedurales disjuntas (`seed >= 900000`):

| Modo | Composite Red Score | Peak Incoming | FC Saturation (s) | Peak 3s Burst | Anti-Ship Hits | Red Losses | Violaciones de niebla / restricciones |
|---|---:|---:|---:|---:|---:|---:|---:|
| Classic C2 (`off`) | 78,92 | 6,39 | 6,69 | 0,39 | 0,69 | 2,43 | 0 / 0 |
| Acommander Tactical | 114,19 (+44,7%) | 11,11 (+73,9%) | 8,84 (+32,1%) | 0,33 | 0,55 | 2,37 | 0 / 0 |
| Acommander Ruthless | 149,52 (+89,5%) | 14,94 (+133,8%) | 8,85 (+32,3%) | 0,54 (+38,5%) | 0,71 | 2,23 (−8,2%) | 0 / 0 |

Validación en navegador con `Quick Sim` del editor de escenarios (5 semillas): Classic 12,0 → Tactical 61,2 → Ruthless 87,9, con 0 errores. RL online: superioridad de +56,2 a +68,2 sobre el C2 clásico emparejado en cada una de las 6 rondas de 160 batallas en vivo. Paridad numérica PyTorch ↔ JS: error máximo de 0,000113 en FP16.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 MB en pesos (264.874 B en safetensors FP16); el cuello de botella es el escenario, no el modelo.
- GPU recomendadas: el entrenamiento documentado usó NVIDIA Tesla T4. Para inferencia no se requiere GPU: el runtime en navegador corre en CPU con `Float32Array`.
- Cabe en GPUs de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: runtime TypeScript propio en navegador (`runtime/model.ts`); verificación de pesos con `inspect_weights.py` (stdlib); entrenamiento con `train/acommander-ai` no está publicada. No publicado. No se publican opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que el pipeline es `reinforcement-learning` y no un modelo de lenguaje servido por esos motores.
- Latencia y throughput: no disponible; la cadencia de emisión está fijada en una directiva cada 2,0 s por diseño del juego.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Acommander-v1 | 129.309 (FP16) | Escenarios de simulación; directiva cada 2,0 s | Composite 149,52 en Held-Out 100 (Ruthless); +89,5% sobre Classic C2 | Apache-2.0 | Hugging Face (Kisara-Lab/Acommander-v1) |
| Classic C2 (heurística base de NTU Intercept) | No aplica (reglas) | No disponible | Composite 78,92 en Held-Out 100 | No disponible | Incluido en el repositorio del juego |
| CDI-nDLSS-2.2 (Kisara-Lab, "sister release") | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (Kisara-Lab/CDI-nDLSS-2.2) |

No se dispone de datos de modelos comparables externos de la misma categoría (coordinadores tácticos compactos entrenados por RL/BC para simulación naval).

## Limitaciones y advertencias

- Checkpoints pendientes de reentrenamiento: los pesos publicados se entrenaron antes de las correcciones de auditoría del PR #169; la propia model card los marca como `pending-retrain-post-pr169-review` y anuncia que v1.1 los sustituirá.
- Sesgos y dominio acotado: entrenado exclusivamente sobre la simulación NTU Intercept con enfrentamiento rojo-azul de la Guerra Fría; se desconoce su validez fuera de ese dominio.
- Alucinación: no aplica en el sentido lingüístico (no genera texto), pero la política puede producir directivas subóptimas en configuraciones fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las condiciones concretas de uso de los datos del juego de origen no se detallan.
- Restricciones de escenario: la evaluación Held-Out 100 se limita a 100 campañas; la varianza en escenarios muy extremos no está cuantificada.
- Fallback: la emisión está limitada a una directiva cada 2,0 s; no se documenta comportamiento en tiempo real de alta frecuencia.
- Idiomas: no disponible.
- Repositorio sin comunidad: 0 descargas y 0 likes, lo que implica ausencia de validación externa hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/Kisara-Lab/Acommander-v1
- Demo en navegador: https://kisara-lab.github.io/game-coldwar-intercept/?acommander=ruthless
- Repositorio del juego: https://github.com/Kisara-Lab/game-coldwar-intercept
- Informe técnico (KL-TR-2026-02): TECHNICAL_REPORT.md en el repositorio del modelo
- Modelo relacionado: https://huggingface.co/Kisara-Lab/CDI-nDLSS-2.2
