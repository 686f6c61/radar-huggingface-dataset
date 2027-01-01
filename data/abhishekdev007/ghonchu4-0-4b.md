# Abhishekdev007/Ghonchu4.0-4B

## Resumen
Ghonchu4.0-4B es un modelo de lenguaje causal de 4.205.751.296 parámetros (etiquetado como 4B) desarrollado por Abhishek Dey (Abhishekdev007) mediante ajuste fino con QLoRA SFT sobre `Qwen/Qwen3.5-4B` y posterior fusión de pesos. Su rasgo diferenciador es una persona fija de Golden Retriever llamada Ghonchu, diseñada para mantener un tono cercano en conversación informal sin degradar tareas técnicas de programación, depuración o explicación de conceptos.

El modelo se publica en formato `safetensors` para la librería `transformers`, con un repositorio de 8,4 GB, licencia WTFPL y pipeline de `text-generation`. La información disponible es muy escasa: no se documentan idiomas (la model card indica únicamente inglés), número de tokens de entrenamiento, contexto máximo, ni resultados de evaluación. Su relevancia actual se limita a un uso experimental o lúdico, ya que el propio autor advierte que es para "usar por diversión" y que el modelo comete errores de forma deliberada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`qwen3_5_text`, según etiquetas del Hub) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en `safetensors`; tamaño del repo 8,4 GB, coherente con precisión de 16 bits) |
| Idiomas soportados | inglés (según model card; el campo de idiomas del Hub es "no disponible") |
| Licencia | WTFPL |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Arquitectura transformer causal heredada de `Qwen/Qwen3.5-4B`, sobre la que se realizó un ajuste fino supervisado (SFT) con QLoRA y posterior fusión de adaptadores en los pesos base. El modelo se etiqueta como conversacional y de generación de texto, con un pipeline `text-generation` y compatibilidad con `endpoints_compatible`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, el número de épocas, ni si hubo etapas de refuerzo con preferencias (RLHF/DPO). Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, modo de razonamiento, etc.). La principal característica declarada es la personalización conversacional: una persona consistente de Golden Retriever combinada con capacidad para código y depuración.

## Capacidades
- Generación de texto conversacional con persona fija (Golden Retriever llamado Ghonchu).
- Generación y explicación de código, depuración y explicación de conceptos técnicos (según descripción del autor; sin métricas que lo cuantifiquen).
- Conversación multi-turno, presumiblemente (el tag `conversational` está presente; no hay datos de contexto máximo).
- No se documenta soporte de tool calling / function calling, agentes o razonamiento multi-paso.
- Idiomas: documentado únicamente inglés en la model card.
- El autor advierte que el modelo produce errores de forma intencionada.

## Casos de uso
- Asistente de conversación lúdico: el modelo puede atender charlas informales manteniendo la persona de Golden Retriever, adecuado para demos o prototipos de chatbots con personalidad.
- Explicación de conceptos a nivel educativo: sirve para explicar ideas simples en tono amable, aunque no hay evaluación que respalde su precisión.
- Borradores de código y ayuda básica de depuración: puede proponer fragmentos y explicar errores; solo apto en entornos de pruebas, dado el aviso del autor sobre errores deliberados.
- Prototipos de investigación sobre personalización de LLM: como caso de estudio de SFT con QLoRA y fusión de pesos sobre un modelo Qwen.
- Pruebas de integración en plataformas `endpoints_compatible`: el tag indica compatibilidad con API de endpoints, útil para validar pipelines de despliegue.
- Generación de contenido creativo con una voz fija de personaje, para guiones breves o ejemplos de estilo conversacional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~8,4 GB en FP16/BF16 según el tamaño de los pesos (4,21 mil millones de parámetros en 16 bits). En cuantización de 8 bits rondaría ~4,5 GB y en 4 bits ~2,5-3 GB (estimaciones teóricas; no hay cuantizaciones publicadas).
- GPU recomendadas: una GPU de 16 GB o más (RTX 4070 Ti/4080/4090, A10, L4) permite ejecutar la versión en 16 bits con margen; para 4 bits bastaría una GPU de 6-8 GB.
- ¿Cabe en GPU de consumo? Sí, en 16 bits en RTX 4080/4090 (16-24 GB) o en cuantización 4 bits en tarjetas de 8 GB, siempre que se generen cuantizaciones desde los pesos `safetensors` (no hay GGUF publicados).
- Opciones de despliegue: `transformers` directamente; vLLM, TGI o llama.cpp/Ollama serían posibles tras convertir y cuantizar a GGUF/otro formato, aunque no está verificado en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ghonchu4.0-4B | 4,21 B | no disponible | WTFPL | HF (`Abhishekdev007/Ghonchu4.0-4B`) | SFT con QLoRA sobre Qwen3.5-4B, persona fija, autor advierte errores |
| Qwen/Qwen3.5-4B (base) | 4 B (aprox.) | no disponible en esta ficha | según su propia licencia | HF | Modelo base del ajuste; sin personalidad fija |
| Otros fine-tunes comunitarios de 4B | ~4 B | variable | variable | HF | Alternativas frecuentes para prototipos lúdicos con persona |

Datos de benchmarks comparativos: no disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser un fine-tune sobre Qwen hereda los sesgos del modelo base.
- Riesgo de alucinación: alto por diseño declarado ("The model makes mistake knowingly"), por lo que no debe usarse en producción sin verificación humana.
- Limitaciones de idioma: documentado solo inglés; sin datos sobre otros idiomas ni contexto máximo.
- Licencia WTFPL: muy permisiva en uso comercial, pero sin garantía explícita de aplicabilidad ni soporte; conviene consultar la licencia del modelo base Qwen antes de uso comercial.
- Caveat para producción: el autor lo destina a uso por diversión ("Use for Fun only"); carece de evaluación publicada, de cuantizaciones verificadas y de documentación de seguridad y mitigación de riesgos.

## Enlaces
- Hugging Face: https://huggingface.co/Abhishekdev007/Ghonchu4.0-4B
- Perfil del autor en Hugging Face: https://huggingface.co/Abhishekdev007
- GitHub del autor: https://github.com/Abhishek20110
- LinkedIn del autor: https://www.linkedin.com/in/abhishek-dey-059b781b9/
