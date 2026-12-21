# ficwm-team/webshop-qwen3.5-2b-sft_il_sweep_11088

## Resumen

`webshop-qwen3.5-2b-sft_il_sweep_11088` es un adaptador LoRA (PEFT) entrenado mediante supervisión fina (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `ficwm-team`. No se trata de un modelo completo, sino de un conjunto de pesos delta que deben cargarse sobre el modelo base Qwen3.5-2B para funcionar. El sufijo del identificador (`sft_il_sweep_11088`) sugiere un barrido experimental de configuraciones de entrenamiento (pre-entrenamiento con imitation learning y distintas tasas de interleaving, según la nomenclatura `pre-il`, `il1p0`, `il2p0`, etc. descrita en la model card).

La model card describe una estructura de directorios (`table15/<method>/seed<42|123|2025>/<pre-il|il1p0|il2p0|il3p0|il4p0>/`) con métodos como IL-only, Forward SFT, Inverse SFT, BDI-SFT y RP-BDI-SFT, y menciona baselines sobre ALFWorld. Esto indica que el adaptador está orientado a tareas de agentes en entornos interactivos (WebShop, ALFWorld), no a generación de texto general. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

Es relevante ahora como ejemplo de adaptadores LoRA especializados para investigación en agentes y aprendizaje por imitación, pero su utilidad práctica está limitada por la ausencia de documentación de rendimiento, licencia y pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | adaptador PEFT/LoRA (requiere modelo base `Qwen/Qwen3.5-2B`) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, un transformer de aproximadamente 2.000 millones de parámetros. La model card indica que el modo de razonamiento (thinking) está deshabilitado durante el uso. El entrenamiento es de tipo SFT (supervised fine-tuning) con múltiples variantes metodológicas: IL-only (imitation learning sin adaptador pre-IL), Forward SFT, Inverse SFT, BDI-SFT y RP-BDI-SFT. Cada método se ejecuta con tres semillas (42, 123 y 2025) y distintas fases de interleaving (`pre-il`, `il1p0`, `il2p0`, `il3p0`, `il4p0`). Los baselines de ALFWorld conservan además IL0.5 e IL1.5.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card remite a `metadata/` para fuentes exactas, parámetros y checksums SHA-256, pero esa información no está incluida en el material disponible. La innovación técnica destacable es la propia organización sistemática del barrido experimental (método × semilla × nivel de interleaving), orientada a comparar estrategias de entrenamiento de agentes.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-2B (no verificados en este adaptador).
- Especialización en tareas de agentes interactivos: WebShop y ALFWorld, según la nomenclatura de la model card.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: orientado a ello por el tipo de entrenamiento (IL/SFT sobre entornos), aunque sin métricas publicadas.
- Capacidades multilingües: no disponibles.
- Modo thinking: deshabilitado explícitamente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el adaptador permite reproducir experimentos de IL-only, Forward SFT, Inverse SFT, BDI-SFT y RP-BDI-SFT sobre WebShop y ALFWorld, comparando semillas y niveles de interleaving. Es adecuado porque el repositorio organiza explícitamente esas variantes.
- Evaluación de estrategias de entrenamiento de agentes: al incluir tres semillas y cinco niveles de interleaving, sirve para medir varianza y robustez de cada método en tareas de compra web simulada.
- Desarrollo de agentes de navegación web en entornos simulados: el adaptador puede cargarse sobre Qwen3.5-2B para ejecutar políticas entrenadas en WebShop, útil en prototipos de agentes que deciden acciones sobre páginas de producto.
- Comparación de métodos BDI frente a SFT estándar: los adaptadores BDI-SFT y RP-BDI-SFT permiten contrastar si el modelado de creencias del agente mejora la política frente a Forward/Inverse SFT en el mismo entorno.
- Reproducibilidad de experimentos: la presencia de checksums SHA-256 en `metadata/` (según la model card) facilita replicar exactamente los pesos y parámetros de cada configuración.
- Base para fine-tuning posterior: al ser un adaptador LoRA ligero sobre un modelo de 2B, puede servir como punto de partida para ajustes adicionales en tareas de agentes con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador LoRA sobre un modelo base de ~2B, el requisito dominante es el del modelo base Qwen3.5-2B (orientativamente entre 4 y 8 GB en cuantizaciones de 4-8 bits, no confirmado en la información proporcionada).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no confirmado; por el tamaño del modelo base (~2B) es plausible en GPUs consumer con VRAM suficiente, pero no hay datos en la ficha.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); no se declaran opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso comercial; debe consultarse la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso en producción.
- Sin métricas publicadas: no hay benchmarks ni evaluación de rendimiento en la información disponible, por lo que no puede verificarse su eficacia.
- Repositorio sin tracción: 0 descargas y 0 likes, lo que reduce la evidencia externa sobre su calidad.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere cargar `Qwen/Qwen3.5-2B`.
- Modo thinking deshabilitado: no se aprovechan capacidades de razonamiento extendido del modelo base.
- Especialización estrecha: orientado a entornos simulados (WebShop, ALFWorld); su comportamiento fuera de esos dominios no está documentado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas: no declarados; no puede asumirse soporte multilingüe.
- Documentación incompleta: la model card remite a `metadata/` para fuentes, parámetros y checksums, pero esos datos no están incluidos en el material disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ficwm-team/webshop-qwen3.5-2b-sft_il_sweep_11088
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
