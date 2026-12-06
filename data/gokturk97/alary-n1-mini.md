# Gokturk97/alary-n1-mini

## Resumen

AstrumN1Mini (publicado en Hugging Face como `Gokturk97/alary-n1-mini`) es un modelo de lenguaje instruido de 0,5 mil millones de parametros desarrollado por Gokturk97 (Göktürk Bağbaşı) y presentado como el primer miembro de la familia Astrum, anteriormente denominada Alary. Se construye como un ajuste fino del modelo base Qwen2.5-0.5B-Instruct, por lo que hereda su arquitectura transformer decoder-only y su tokenizador, y esta orientado explicitamente al turco y al ingles.

El modelo resuelve un nicho muy concreto: ofrecer una linea base pequena, rapida y de licencia permisiva para experimentacion con instrucciones en turco, uso local ligero y como punto de partida para los siguientes modelos de la serie N (N1.1 mini, N2 mini de 2B y modelos mayores). Su contexto declarado es de 32.768 tokens y su licencia Apache-2.0, lo que facilita su reutilizacion comercial sin restricciones adicionales.

Su relevancia actual es limitada pero clara: dentro del ecosistema de modelos pequenos para lenguas de recursos medios como el turco, aporta un artefacto reproducible y abierto, entrenado con 10 millones de tokens de datos de instrucciones en turco sobre dos GPU NVIDIA T4 en Kaggle. No compite en capacidad general con modelos de mayor tamano, y el propio autor advierte de sus limitaciones en conocimiento factual, aritmetica y razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con cuantizaciones estandar de transformers/safetensors) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de aproximadamente 494 millones de parametros. No se documentan cambios arquitectonicos propios respecto al modelo base: se mantienen el tokenizador, la disposicion de capas y el esquema de atencion de Qwen2.5. La ventana de contexto declarada es de 32.768 tokens, coherente con la familia Qwen2.5.

El entrenamiento consistio en un ajuste fino supervisado sobre 10 millones de tokens de datos de instrucciones en turco, ejecutado en Kaggle con 2 GPU NVIDIA T4. La model card no especifica la composicion exacta del dataset, el numero de epochs, la tasa de aprendizaje ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO; tampoco menciona innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, etc.). El enfasis del autor esta en el dominio del turco como idioma de instrucciones, complementado por la competencia en ingles heredada del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles, con plantilla de chat compatible con `apply_chat_template`.
- Seguimiento de instrucciones basicas en turco, fruto del ajuste fino sobre 10M de tokens de instrucciones.
- Generacion de codigo y matematicas a nivel basico, limitada por el tamano del modelo (el autor advierte de debilidad en aritmetica).
- Capacidad multilingue restringida a turco e ingles; otros idiomas no son objetivo del entrenamiento.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No se documenta soporte explicito de tool calling, function calling, modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en turco: el modelo puede mantener dialogos multi-turno sencillos con la plantilla de chat de Qwen2.5, lo que permite validar flujos de producto antes de invertir en modelos mayores.
- Linea base para experimentacion academica: util como referencia de partida (baseline) en estudios sobre ajuste fino de modelos pequenos para turco, gracias a su licencia Apache-2.0 y a su reproducibilidad sobre hardware modesto.
- Generacion de texto asistida en local: al tratarse de un modelo de 0,5B, puede ejecutarse en portatiles y equipos sin GPU dedicada para tareas de redaccion breve, resumenes cortos o reformulacion de frases.
- Filtrado y clasificacion ligera de texto en turco: con prompts adecuados puede etiquetar o reformatear contenido en pipelines de preprocesamiento, donde la latencia y el coste importan mas que la precision absoluta.
- Educacion y demos interactivas: su tamano permite desplegarlo en entornos docentes o notebooks para ilustrar el funcionamiento de un LLM instruido sin infraestructura costosa.
- Punto de partida para ajustes finos especializados: al estar bajo Apache-2.0 y sobre una base bien documentada, sirve como inicializacion para fine-tunings de dominio en turco (atencion al cliente, documentacion tecnica) con presupuesto reducido.
- Generacion de datos sinteticos de bajo coste: puede producir borradores o variaciones de texto en turco para aumentar datasets, siempre con revision humana posterior por su tendencia a la alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; solo describe cualitativamente las limitaciones del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 1 GB para los pesos (494M parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,5-0,7 GB; en 4 bits, alrededor de 0,3-0,5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entreno en 2x NVIDIA T4, lo que indica que la inferencia cabe holgadamente en T4, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer y en CPU: es viable en equipos sin GPU dedicada, aunque con mayor latencia.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp/Ollama mediante conversion a GGUF, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU y throughput alto en lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AstrumN1Mini | 0,5B | 32.768 | tr, en | Apache-2.0 | Ajuste fino de Qwen2.5-0.5B-Instruct con 10M tokens de instrucciones en turco |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | multilingue | Apache-2.0 | Modelo base; cobertura multilingue mas amplia y alineacion mas completa |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | multilingue | Apache-2.0 | Mayor capacidad general a costa de mas recursos |
| SmolLM2-360M-Instruct | 0,36B | 8.192 (aprox.) | principalmente en | Apache-2.0 | Alternativa pequena orientada a ingles, sin foco en turco |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para AstrumN1Mini que permitan contrastarlo con estas alternativas.

## Limitaciones y advertencias

- Conocimiento factual poco fiable, en especial en geografia: el autor advierte de que las capitales de paises pueden ser incorrectas.
- Aritmetica y razonamiento multi-paso debiles, consecuencia directa del tamano de 0,5B.
- Tendencia a alucinar con confianza; no debe usarse para decisiones medicas, legales, financieras ni de alto riesgo.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de sesgos heredados del modelo base y de los 10M de tokens de instrucciones en turco, cuya composicion no se detalla.
- No se documentan evaluaciones de seguridad, filtrado de contenido ni alineacion adicional (RLHF/DPO).
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de benchmarks y de garantias de calidad hace recomendable una evaluacion propia antes de desplegarlo en produccion.
- El repositorio tiene un volumen de descargas bajo (77 en el momento de la consulta) y ninguna marca de like, lo que sugiere poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gokturk97/alary-n1-mini
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Perfil del autor: https://huggingface.co/Gokturk97
