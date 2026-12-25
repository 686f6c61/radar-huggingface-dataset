# lucasgelfond/LFM3-1.7B-DFlash2-CoreML

## Resumen

LFM3-1.7B-DFlash2-CoreML es una conversión no oficial del drafter DFlash2 de LiquidAI para el modelo LFM3-1.7B, empaquetada como modelo Core ML para ejecutarse en el Apple Neural Engine. Lo publica el usuario lucasgelfond y deriva directamente de LiquidAI/LFM3-1.7B-DFlash2. No es un modelo generativo autónomo: su única función es proponer tokens candidatos que el modelo objetivo LFM3-1.7B verifica, lo que acelera la decodificación especulativa.

La relevancia de esta conversión es de despliegue: permite usar decodificación especulativa en dispositivos Apple con iOS 18 o macOS 15 sin depender de la GPU para el drafter, al moverlo al Neural Engine. Los pesos se cuantizan a 8 bits y el repositorio ocupa 0,7 GB. El autor documenta que, en su Mac de prueba, esta versión en Neural Engine no supera al drafter original ejecutado en GPU (127-132 frente a 130-174 tokens por segundo), con unos 1,75 tokens propuestos aceptados por ronda.

Se trata de una pieza de infraestructura para pipelines de inferencia local en Apple silicon, no de un modelo para uso directo en tareas de generación, razonamiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash2 (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible (modelo base de 1,7B; el drafter deriva de el) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible; procesa hasta 16 filas nuevas del contexto del modelo objetivo por paso |
| Tipos de cuantizacion | Pesos cuantizados a 8 bits; cabecera de salida de LFM3-1.7B integrada desde pesos QAD Q4_0; codebooks en float16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Core ML (.mlpackage), mas codebooks.bin y drafter.json |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash2 convertido de safetensors a Core ML. Opera en un solo paso: lee hasta 16 filas nuevas del contexto capturado del modelo objetivo y puntúa un bloque de 15 tokens candidatos. Incluye la cabecera de salida de LFM3-1.7B (construida a partir de sus pesos QAD Q4_0) y excluye la capa `fc`, de modo que recibe las capas capturadas del objetivo después de `fc`. Los dos codebooks del selector de candidatos (predecesor y sucesor, cada uno de 128.000 x 256 en float16) se entregan en un fichero aparte que debe gestionar quien invoca el modelo.

No se dispone de información sobre el entrenamiento del drafter original (datos, número de tokens, composición del dataset ni si hubo RLHF o DPO). La conversión es únicamente de formato y cuantización: no documenta reentrenamiento ni ajuste.

## Capacidades

- Propuesta de tokens candidatos para decodificación especulativa sobre LFM3-1.7B: puntúa bloques de hasta 15 tokens a partir de hasta 16 filas de contexto del objetivo.
- Aceleración de la inferencia del modelo objetivo mediante verificación de candidatos; no genera texto por sí mismo.
- Ejecución en Apple Neural Engine en dispositivos con iOS 18 o macOS 15.
- Integración con la cabecera de salida del objetivo ya incorporada, lo que simplifica el pipeline de verificación.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües propias: depende en su totalidad del modelo objetivo.

## Casos de uso

- Inferencia local acelerada en Mac con Apple silicon: usar el drafter en el Neural Engine mientras LFM3-1.7B QAD Q4_0 se ejecuta en la GPU, liberando capacidad de GPU para el modelo objetivo.
- Aplicaciones iOS 18 con generación en dispositivo: integración en apps que ejecutan LFM3-1.7B localmente y necesitan reducir la latencia por token con decodificación especulativa.
- Aplicaciones macOS 15 de asistencia en tiempo real: autocompletado o chat local con presupuesto de latencia ajustado, donde la verificación por bloques reduce el número de pasos de decodificación.
- Pipelines de inferencia con presupuesto térmico y energético limitado: al delegar la propuesta al Neural Engine, se reduce el uso continuado de GPU en portátiles.
- Experimentación en decodificación especulativa: el repositorio expone el mask token, la base RoPE y la escala de los embeddings en drafter.json, lo que permite reproducir y analizar la tasa de aceptación (~1,75 tokens propuestos por ronda en la prueba del autor).
- Evaluación comparativa de aceleradores en Apple silicon: permite medir drafter en Neural Engine frente a drafter en GPU con el mismo modelo objetivo y confirma qué opciones son viables en cada chip.
- Integración en frameworks Core ML propios: al ser un .mlpackage, encaja en pipelines nativos de Apple sin necesidad de conversiones adicionales.

## Benchmarks y rendimiento

Datos del autor en un Mac con Apple silicon, con LFM3-1.7B QAD Q4_0 en GPU, tres prompts de 256 tokens, decodificación greedy y una sola ejecución:

| Configuracion | Tokens por segundo |
|---|---|
| Sin drafter | 99-99-99 |
| Este drafter en Neural Engine | 127-106-132 |
| Drafter original en GPU | 174-130-162 |

Tasa de aceptación: aproximadamente 1,75 tokens propuestos aceptados por ronda. El autor señala que esta versión no fue más rápida que el drafter en GPU en ese equipo. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 0,7 GB para el repositorio (drafter.mlpackage, codebooks.bin, drafter.json).
- Ejecución en el Apple Neural Engine; requiere iOS 18 o macOS 15.
- Modelo objetivo necesario: LFM3-1.7B en QAD Q4_0 ejecutado en GPU para la verificación.
- GPUs recomendadas: hardware Apple silicon (Mac o dispositivos Apple); no se proporcionan cifras de VRAM específicas.
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA o AMD; el artefacto es específico de Core ML y Apple silicon.
- Opciones de despliegue: Core ML / Neural Engine; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: 106-132 tokens por segundo con el pipeline completo en el Mac de prueba del autor (ver tabla de benchmarks); latencia no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Destino | RPS autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DFlash2-CoreML (este) | Core ML (.mlpackage) | Apple Neural Engine | 106-132 (con objetivo QAD Q4_0 en GPU) | LFM Open License v1.0 | Hugging Face, conversión no oficial |
| LiquidAI/LFM3-1.7B-DFlash2 | safetensors | GPU | 130-174 (misma prueba) | LFM Open License v1.0 | Hugging Face, oficial |
| LFM3-1.7B sin drafter | no disponible | GPU | 99-99-99 (misma prueba) | LFM Open License v1.0 | Hugging Face, oficial |

No se dispone de datos sobre otros drafters comparables en Core ML en la información proporcionada.

## Limitaciones y advertencias

- Es un drafter únicamente: no puede generar texto por sí solo y carece de sentido fuera de un pipeline con LFM3-1.7B como modelo objetivo.
- Conversión no oficial, realizada por un tercero y no por LiquidAI; no cuenta con soporte del desarrollador original.
- En la prueba del autor, el rendimiento en Neural Engine (106-132 tokens/s) es inferior al del drafter original en GPU (130-174 tokens/s).
- Requiere iOS 18 o macOS 15; no funciona en versiones anteriores ni en plataformas fuera de Apple.
- Licencia LFM Open License v1.0: es necesario revisar sus condiciones antes de cualquier uso comercial o redistribución.
- El fichero codebooks.bin (128.000 x 256 en float16 por codebook) debe gestionarse desde el código llamante; no está integrado en el .mlpackage.
- La capa `fc` está excluida: el invocador debe entregar las capas capturadas del objetivo después de `fc`, lo que exige un pipeline de captura específico.
- Idiomas soportados y sesgos no disponibles en la documentación.
- Riesgo de alucinación no aplica al drafter en sí, pero afecta al modelo objetivo verificado.
- El repositorio no registra descargas ni valoraciones (0 descargas, 0 likes en el momento de la consulta), por lo que no existe validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucasgelfond/LFM3-1.7B-DFlash2-CoreML
- Modelo base (drafter DFlash2 original): https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: fichero LICENSE en el repositorio del modelo
