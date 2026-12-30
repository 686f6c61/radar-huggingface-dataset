# jonpark0/Qwen4-35B-A3B-korean-medicine-lora

## Resumen

`jonpark0/Qwen4-35B-A3B-korean-medicine-lora` es un adaptador LoRA publicado en Hugging Face que especializa el modelo base `Qwen/Qwen4-35B-A3B` en terminologia y literatura de medicina tradicional coreana (hanuihak / 한의학). Lo desarrolla el usuario jonpark0 y se distribuye como repositorio PEFT con pesos en safetensors (0.1 GB), con licencia Apache 2.0 y alcance linguistico exclusivamente coreano (`ko`).

El adaptador se entrena sobre 32.000 ejemplos procedentes de servicios publicos de literatura clasica de medicina coreana (preguntas y respuestas, traduccion de textos antiguos, resumenes de capitulos) y de datos abiertos de terminologia y ontologia medica. El modelo base es un Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del identificador; el adaptador solo ajusta capas de atencion y el shared expert, sin tocar los expertos enrutados ni los codificadores de vision o audio.

Su relevancia es acotada: se trata de un adaptador de investigacion no comercial, con 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte explicitamente de que no debe usarse para juicio medico real (diagnostico o prescripcion). Resulta interesante como caso de estudio de ajuste eficiente de un MoE grande sobre un dominio especializado y de bajo recurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `Qwen/Qwen4-35B-A3B`; solo se ajustan capas de atencion y shared expert |
| Parametros totales | 17.571.840 parametros de LoRA (adaptador); el modelo base tiene 35.000 millones segun su nomenclatura |
| Parametros activos | 3.000 millones en el modelo base (segun nomenclatura A3B); no disponible para el adaptador |
| Longitud de contexto | no disponible (el entrenamiento se realizo con un maximo de 768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio PEFT/LoRA, 0.1 GB) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 32, alpha 32, dropout 0.05, tasa de aprendizaje 1e-4 con decaimiento coseno, tamano de batch 16 y una longitud maxima de 768 tokens durante 1 epoca. Se aplica a 170 capas: atencion (q/k/v/o_proj) en 10 capas y el shared expert en 40 capas. No se entrenan los pesos de los expertos enrutados del MoE, ni existen capas de codificador de imagen o audio en el adaptador. Las 10 proyecciones `index_qk_proj` figuran en la configuracion pero no se entrenaron (su `lora_B` es cero), por lo que no afectan a la salida.

Los datos de entrenamiento suman 32.000 registros: 16.000 pares de preguntas y respuestas sobre literatura clasica y textos modernos, 5.440 ejemplos de traduccion de textos antiguos y 1.449 resumenes de capitulos y secciones, procedentes del servicio de informacion de literatura clasica del Instituto de Medicina Coreana (portal de datos publicos de Corea), mas 9.111 registros de terminologia y ontologia medica abierta (definiciones, composicion de formulas, indicaciones y sinonimos de materias medicinales) bajo Apache 2.0. Los items de examen no se incluyeron en el entrenamiento, aunque 12 de los 600 items de evaluacion tenian la misma respuesta en los datos de entrenamiento (7 de preguntas y respuestas y 5 de definiciones de terminos). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en coreano sobre dominio de medicina tradicional coreana (hanuihak).
- Responder preguntas sobre literatura clasica y textos modernos de la disciplina.
- Traduccion de textos antiguos al coreano moderno.
- Resumen de capitulos y secciones de obras clasicas.
- Recuperacion y definicion de terminologia medica: definiciones, composicion de formulas, indicaciones y sinonimos de materias medicinales.
- Herencia de las capacidades del modelo base `Qwen/Qwen4-35B-A3B`, no documentadas en el repositorio del adaptador.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion academica en medicina clasica coreana: usar el adaptador para traducir pasajes de tratados antiguos y comparar terminologia historica con literatura secundaria, aprovechando la mejora en F1 de traduccion (44,8 a 72,8).
- Construccion de bases de conocimiento y ontologias: extraer definiciones, composicion de formulas y sinonimos de materias medicinales de forma semiautomatica para normalizar vocabulario en un proyecto de ontologia.
- Busqueda semantica sobre corpus historicos: generar respuestas y resumenes de capitulos que sirvan como capa de recuperacion en un indice documental interno.
- Prototipos de tutoria educativa no clinica: responder preguntas de contenido historico y terminologico en un entorno de estudio de la disciplina, siempre con revision humana.
- Evaluacion de tecnicas de ajuste eficiente: servir de referencia reproducible para investigar LoRA sobre MoE sin entrenar los expertos enrutados.
- Analisis comparativo de terminologia: cotejar sinonimos y variantes historicas de nombres de materias medicinales frente a nomenclatura moderna en estudios filologicos.
- Generacion de material de estudio divulgativo: resumir secciones de textos clasicos para apuntes, con validacion posterior por especialistas.

## Benchmarks y rendimiento

El autor publica resultados de antes y despues del ajuste en KMMLU-Pro-2026 (respuesta multiple correcta) y en un conjunto propio de 600 preguntas no usadas en entrenamiento, medido con F1 a nivel de caracter.

| Metrica | Antes | Despues | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: medico hanuihak + farmaceutico hanuihak | 66,2 % | 74,1 % | +7,9 |
| KMMLU-Pro-2026: medico hanuihak | 56,5 % | 68,8 % | +12,3 |
| KMMLU-Pro-2026: farmaceutico hanuihak | 77,2 % | 80,1 % | +2,9 |
| KMMLU-Pro-2026: medico | 72,9 % | 80,5 % | +7,5 |
| KMMLU-Pro-2026: farmaceutico | 75,4 % | 80,1 % | +4,7 |
| F1: preguntas y respuestas de literatura hanuihak | 20,2 | 41,2 | +21,0 |
| F1: traduccion de textos antiguos | 44,8 | 72,8 | +28,1 |
| F1: definicion de terminos | 16,9 | 22,4 | +5,5 |
| F1: composicion de formulas | 21,8 | 46,7 | +24,9 |
| F1: indicaciones | 18,1 | 26,6 | +8,5 |
| F1: sinonimos de materias medicinales | 26,1 | 37,2 | +11,1 |

No se han publicado resultados de benchmarks frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 0,1 GB en disco; en inferencia se suma al modelo base, cuyo requisito exacto no esta disponible.
- El modelo base es MoE de 35.000 millones de parametros totales con 3.000 millones activos; la VRAM practica depende de la cuantizacion del base y no aparece en el repositorio.
- GPU recomendadas: no disponible. Para un base de este tamano en precision nativa se requieren aceleradores de clase centro de datos (A100, H100 o similar); en GPU de consumo solo seria viable con cuantizacion agresiva, dato no documentado.
- Despliegue: el adaptador se carga con la libreria PEFT sobre el base; el uso de vLLM, llama.cpp, Ollama o TGI con adaptadores no esta documentado en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables (adaptadores LoRA de dominio medico coreano sobre bases MoE de este tamano).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-korean-medicine-lora (jonpark0) | 17,6 M de LoRA sobre base de 35 B MoE | no disponible | KMMLU-Pro-2026 hanuihak 74,1 % | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador es solo para investigacion no comercial, pese a que la etiqueta de licencia es Apache 2.0; existe ambiguedad entre la declaracion de la model card y el campo de licencia.
- No debe usarse para juicio medico real, como diagnostico o prescripcion; el propio autor advierte de que puede presentar contenido incorrecto como si fuera cierto.
- Riesgo de alucinacion en terminos, composicion de formulas e indicaciones, agravado por los valores F1 modestos en definiciones (22,4), indicaciones (26,6) y sinonimos (37,2).
- 12 de los 600 items de evaluacion tenian respuesta identica en el conjunto de entrenamiento, lo que introduce un sesgo pequeno pero real en las cifras reportadas.
- Ambito linguistico restringido al coreano; no hay evidencia de capacidades en otros idiomas.
- Entrenado con un maximo de 768 tokens, por debajo de la ventana de contexto del base; el comportamiento sobre entradas largas no esta documentado.
- Los expertos enrutados del MoE no se ajustaron, por lo que la especializacion procede solo de atencion y shared expert y podria ser fragil fuera del dominio.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa ni pipeline declarado.

## Enlaces

- https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora
- https://huggingface.co/Qwen/Qwen4-35B-A3B (modelo base)
