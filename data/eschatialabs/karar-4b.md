# eschatialabs/Karar-4B

## Resumen

Karar-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por Eschatia Labs (laboratorio independiente sin ánimo de lucro) y afinado a partir de `internlm/Intern-Decision-4B`. No es un modelo de chat generalista: está especializado en clasificación de texto, enrutamiento (routing) y toma de decisiones con probabilidades calibradas, con foco en turco y soporte secundario de inglés. Su salida es una distribución de probabilidad sobre un conjunto de opciones etiquetadas, no texto libre.

La propuesta técnica se apoya en predicción conforme (conformal prediction) y calibración explícita: el modelo devuelve puntuaciones calibradas para cada opción, con la posibilidad de abstenerse mediante una opción `unknown`. Forma parte de la familia JevAlt, que incluye Deem-4B (inglés) y Wähler-4B (alemán), y está pensado para ejecutarse localmente en dispositivos modestos: la build Q4_K_M ocupa 2,71 GB y consume 3,03 GB de RAM en pico con contexto de 4k.

Es relevante ahora porque cubre un nicho poco atendido: modelos pequeños, ejecutables en local, que devuelven decisiones calibradas en lugar de texto generativo, con licencia Apache-2.0 y despliegue sencillo vía llama.cpp, Ollama, LM Studio o Docker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `internlm/Intern-Decision-4B`, familia `qwen3_5` según tags); detalles internos no disponibles |
| Parametros totales | 4B (según model card; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la card cita pruebas con contexto de 4k) |
| Tipos de cuantizacion | GGUF Q4_K_M (build publicada aparte); otras cuantizaciones no disponibles |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo principal), GGUF (repo `Karar-4B-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de `internlm/Intern-Decision-4B` como base y se afina sobre el dataset `mertkayacs/jevalt-data` (también referenciado como `eschatialabs/jevalt-data`). La card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los tags del repositorio apuntan a una arquitectura de la familia `qwen3_5` con pesos en safetensors y compatibilidad con `transformers`.

La innovación central no está en la arquitectura sino en el formato de salida y la calibración: el modelo responde con tokens de decisión que codifican la opción elegida, y el servidor JevAlt aplica la calibración correspondiente para convertir esas salidas en probabilidades calibradas. La card menciona soporte para preguntas de elección múltiple, preguntas sí/no, puntuaciones ordenadas y una opción `unknown` con abstención (`abstain: true`). También se reporta una métrica de "planted instruction flips" del 19,0% (frente al 36,0% de Kev-4B), que mide la resistencia a instrucciones inyectadas en el texto de entrada.

## Capacidades

- Clasificación de texto con salida probabilística calibrada sobre opciones etiquetadas.
- Enrutamiento (routing) de peticiones o tickets hacia categorías definidas por el usuario.
- Toma de decisiones de un solo paso ("system one"): el modelo elige la siguiente acción de una lista etiquetada.
- Preguntas de elección múltiple, preguntas binarias sí/no y puntuaciones ordenadas.
- Abstención explícita mediante la opción `unknown` para entradas fuera de dominio.
- Modo de razonamiento configurable (`reasoning: "off"` en el ejemplo de la card).
- Capacidad image-text-to-text declarada en los tags del repositorio, aunque la card no detalla el uso multimodal.
- Multilingüe limitado: turco como idioma principal e inglés como secundario.
- Integración con el servidor JevAlt (API estilo `/v1/systemone`) y con `localdive` como modelo de decisión.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista de equipos con criterios (facturación, soporte técnico, ventas, cuenta) y devuelve la distribución de probabilidad por equipo. El ejemplo de la card muestra una confianza del 91,4% para facturación en un caso de doble cobro.
- Triage en atención al cliente: con la opción de abstención activada, las consultas ambiguas o fuera de dominio se derivan a revisión humana en lugar de forzar una clasificación errónea.
- Clasificación de documentos en pipelines internos: etiquetado de correos, formularios o informes en categorías predefinidas, ejecutándose en local sin enviar datos a la nube.
- Moderación y filtrado de contenido: decisiones binarias sí/no con probabilidad calibrada para decidir si un texto requiere revisión.
- Agentes locales con `localdive`: selección de la siguiente acción etiquetada en cada paso de un flujo automatizado, sustituyendo llamadas a APIs externas.
- Sistemas de decisión en el borde (on-device): aplicaciones en dispositivos con 3-4 GB de RAM disponible que necesitan clasificación en turco sin conexión.
- Evaluación de riesgo con umbral calibrado: uso de las probabilidades calibradas para fijar umbrales de escalado o derivación con garantías estadísticas.

## Benchmarks y rendimiento

| Metrica | Karar-4B | Kev-4B (referencia) |
|---|---|---|
| Precision en decisiones turcas held-out | 96,8% | 87,1% |
| Brier score | 0,058 | 0,214 |
| Planted instruction flips | 19,0% | 36,0% |
| Live test (4 oct 2026) | 113/130 | no disponible |

La propia card advierte de que el conjunto de test proviene del mismo pipeline de datos que el entrenamiento, por lo que la precisión held-out debe interpretarse con cautela. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,03 GB de RAM en pico con la build Q4_K_M y contexto de 4k; el archivo Q4_K_M pesa 2,71 GB. Los pesos completos en safetensors ocupan 9,4 GB de repositorio.
- GPU recomendadas: no se especifican en la card; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o superiores con los pesos completos, y en cualquier GPU con 4-6 GB usando Q4_K_M.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M; también funciona en CPU.
- Opciones de despliegue: llama.cpp (backend del servidor JevAlt), Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub, ModelScope, Kaggle y el backend de Transformers de JevAlt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision turca | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B | 4B | no disponible | 96,8% (held-out) | Apache-2.0 | HF, Ollama, LM Studio, Docker |
| Kev-4B | no disponible | no disponible | 87,1% (held-out) | no disponible | no disponible |
| Deem-4B | 4B (familia JevAlt) | no disponible | no disponible (inglés) | Apache-2.0 (según repo JevAlt) | HF |
| Wähler-4B | 4B (familia JevAlt) | no disponible | no disponible (alemán) | Apache-2.0 (según repo JevAlt) | HF |

Los tres modelos de la familia JevAlt comparten arquitectura de decisión y despliegue; se diferencian por idioma. Kev-4B aparece en la card como referencia comparativa, pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- El conjunto de evaluación held-out procede del mismo pipeline que los datos de entrenamiento, por lo que la precisión reportada puede estar sobreestimada respecto a datos reales fuera de distribución.
- El modelo está especializado en decisiones sobre opciones etiquetadas; no es adecuado para generación de texto libre, razonamiento abierto ni conversación generalista.
- Soporte de idiomas limitado a turco e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada; las pruebas citadas usan 4k, y no hay garantías por encima de ese valor.
- Riesgo de alucinación en el sentido de clasificaciones incorrectas con alta confianza; la calibración mitiga pero no elimina este riesgo.
- El 19,0% de "planted instruction flips" indica que instrucciones inyectadas en la entrada pueden alterar la decisión en aproximadamente una de cada cinco pruebas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (`internlm/Intern-Decision-4B`) por si impone condiciones adicionales.
- El recuento de parámetros de 4B no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- La card incluye avisos de patrocinio y enlaces promocionales; no afectan al uso técnico pero conviene tenerlos en cuenta al evaluar la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Karar-4B
- Builds GGUF: https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Página del proyecto Karar-4B: https://jevalt.mertkayacs.com/models/karar-4b/
- Repositorio JevAlt: https://github.com/mertkayacs/jevalt
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- localdive (proyecto relacionado): https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Demo Emberwick: https://emberwick.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Modelo base: https://huggingface.co/internlm/Intern-Decision-4B
