# benjaminsinzore/basqui-4b-v1

## Resumen

Basqui-4b-v1 es un ajuste fino (fine-tuning) del modelo Qwen3-4B, publicado por el usuario benjaminsinzore en Hugging Face. El modelo parte de la version cuantizada en 4 bits de Unsloth (`unsloth/Qwen3-4B-unsloth-bnb-4bit`) y ha sido entrenado empleando la libreria Unsloth junto con TRL de Hugging Face, lo que permite un entrenamiento aproximadamente el doble de rapido que un flujo convencional.

Se trata de un modelo de generacion de texto de 4 mil millones de parametros, orientado a conversacion, que hereda la arquitectura transformer de la familia Qwen3. La model card es extremadamente escueta: no documenta el dataset de ajuste, el numero de tokens de entrenamiento, el proposito concreto del fine-tuning ni los resultados obtenidos, por lo que la mayor parte de las especificaciones tecnicas deben inferirse del modelo base.

Su relevancia es limitada en el estado actual: el repositorio registra 0 descargas y 0 likes, el tamano del repo aparece como 0.0 GB y no se han publicado evaluaciones. Debe considerarse un experimento de ajuste personal mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4 mil millones (heredado del modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contextos largos, pero el autor no lo documenta) |
| Tipos de cuantizacion | el modelo base de partida esta en 4 bits (bnb-4bit); el autor no detalla las cuantizaciones publicadas |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `unsloth/Qwen3-4B-unsloth-bnb-4bit`, es decir, una version de Qwen3-4B cuantizada en 4 bits con bitsandbytes y preparada por Unsloth para entrenamiento eficiente. La arquitectura subyacente es la de Qwen3, un transformer decoder-only con atencion por cabezas de consulta agrupadas (GQA) y mecanismos de razonamiento de la familia Qwen3, aunque el autor no aporta detalles adicionales.

El entrenamiento se realizo con Unsloth y TRL, segun indica la model card, con una mejora de velocidad de aproximadamente 2x respecto a un flujo estandar. No se especifica el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documenta si el ajuste preserva el modo de razonamiento (thinking mode) del modelo base ni si se modifico la plantilla de chat.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B.
- Razonamiento y matematicas basicas, en la medida en que el ajuste no las haya degradado (no verificado).
- Generacion de codigo, presumiblemente conservada del modelo base (no documentada por el autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles; el modelo base Qwen3 es multilingue, pero el ajuste no lo documenta.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede emplearse para experimentar con dialogos multi-turno, aunque su falta de documentacion y evaluacion lo hace adecuado solo para entornos de prueba.
- Fine-tuning posterior sobre dominios especificos: al ser un checkpoint ya ajustado y con licencia Apache 2.0, puede servir como punto de partida para nuevos ajustes con Unsloth.
- Investigacion sobre eficiencia de entrenamiento: resulta util como ejemplo de flujo Unsloth + TRL sobre un modelo de 4B cuantizado en 4 bits.
- Generacion de texto en ingles para tareas creativas o de resumen, siempre que se valide la calidad con evaluaciones propias.
- Despliegue en hardware de consumo para pruebas: al derivar de un modelo de 4B, puede ejecutarse en GPUs consumer con cuantizacion adicional (no verificada por el autor).
- Educacion y demostraciones: sirve para ilustrar el proceso de publicacion de un fine-tuning en Hugging Face, aunque no como referencia de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4B en FP16 requiere del orden de 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB, pero estas cifras no han sido verificadas para este checkpoint.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que funcione en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o superiores, pero el autor no lo documenta.
- Cabe en GPU consumer: probablemente si, segun el tamano del modelo base, aunque no esta confirmado.
- Opciones de despliegue: transformers (libreria declarada) y text-generation-inference (tag presente). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI mas alla del tag.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| basqui-4b-v1 | 4B | no disponible | apache-2.0 | Hugging Face (0 descargas) | Fine-tuning sin documentar ni evaluar |
| Qwen3-4B (modelo base) | 4B | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo oficial, con model card completa y evaluaciones publicadas |
| Qwen3-4B-unsloth-bnb-4bit | 4B | no disponible en esta ficha | apache-2.0 | Hugging Face | Version cuantizada en 4 bits para entrenamiento eficiente |

La comparativa se limita a la familia de origen porque no se dispone de datos de rendimiento del modelo ajustado que permitan contrastarlo con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset, el objetivo del ajuste y los resultados: no es posible evaluar su calidad ni su comportamiento esperado.
- Riesgo elevado de alucinacion y de degradacion respecto al modelo base, al no haberse publicado evaluaciones.
- Idiomas: la model card solo declara ingles, pese a que el modelo base es multilingue; el ajuste podria haber reducido el soporte de otros idiomas.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio practicamente vacio (0.0 GB, 0 descargas): no hay evidencia de que los pesos esten correctamente subidos ni de que el modelo funcione.
- No apto para produccion sin una evaluacion propia exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benjaminsinzore/basqui-4b-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
