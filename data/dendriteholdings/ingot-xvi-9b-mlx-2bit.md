# dendriteholdings/Ingot-XVI-9B-MLX-2bit

## Resumen

Ingot-XVI-9B-MLX-2bit es un espejo público de un modelo que ganó en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que se mantiene más próxima a él. Se trata de un ajuste fino del modelo Ternary Bonsai 2 9B de Prism ML, con los mismos códigos ternarios y el resto de pesos reajustados por el minero para acercarlo a Qwen3.5-9B. El paquete está empaquetado para Apple Silicon mediante MLX.

El modelo contiene 9.410.903.280 parámetros reales según los safetensors, empaquetados a 2,25 bits por peso (códigos de 2 bits con escala y sesgo fp16 cada 128 pesos), lo que resulta en un repositorio de 3,46 GB. La torre de visión, la configuración, el tokenizador y los vectores de signo de Hadamard provienen del modelo base de Prism ML y no se modifican en la competición.

Su relevancia radica en que demuestra un flujo de cuantización competitiva orientada a la fidelidad respecto a un profesor BF16, con una divergencia KL de 0,06978 frente a la del modelo que superó (0,07253) en la misma evaluación. Es un artefacto de investigación más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, empaquetado prism_hadamard_qwen35) |
| Parametros totales | 9.410.903.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria a 2,25 bits por peso (códigos 2-bit, escala fp16 y sesgo por bloque de 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit) |

## Arquitectura y entrenamiento

El modelo parte de Ternary Bonsai 2 9B de Prism ML, un transformer de aproximadamente 9,4 mil millones de parámetros cuyos pesos se representan con códigos ternarios. El minero de la subred Ingot reajustó los pesos restantes para acercar la distribución de salida a la de Qwen3.5-9B, manteniendo intactos los códigos ternarios y las escalas por bloque. La conversión a MLX preserva cada bloque de 128 pesos con su escala fp16 y sesgo −d, de modo que cada peso decodifica al mismo valor que usa el kernel gguf.

La innovación técnica principal es el empaquetado `prism_hadamard_qwen35`, que aplica transformaciones de Hadamard con vectores de signo para mejorar la cuantización extrema. Este formato no lo carga mlx-lm de serie; requiere MTPLX. El repositorio no incluye cabeza de borrador MTP, por lo que la decodificación es de un token por paso. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation).
- Razonamiento y respuesta a instrucciones heredados del profesor Qwen3.5-9B, sujetos a la fidelidad de la cuantización.
- Capacidad de visión potencial, ya que la torre de visión proviene del modelo base de Prism ML, aunque no se detalla su funcionamiento en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en cuantización extrema: sirve como referencia para estudiar cómo se degrada la fidelidad respecto a un profesor BF16 a 2,25 bits por peso, usando la métrica KL publicada.
- Despliegue en Apple Silicon con recursos limitados: los 3,46 GB de pesos permiten ejecutar un modelo de 9,4 mil millones de parámetros en equipos con memoria unificada moderada mediante MTPLX.
- Evaluación comparativa de subredes Bittensor: útil para reproducir y auditar los resultados de la competición Ingot y comparar envíos de mineros.
- Prototipado de asistentes conversacionales en local: con MTPLX sirviendo una API compatible con OpenAI, se puede integrar en aplicaciones de chat sin depender de la nube.
- Experimentación con formatos de pesos MLX: el paquete `prism_hadamard_qwen35` sirve para probar cargadores y kernels alternativos a mlx-lm.
- Base para ajustes finos posteriores: al conservar la estructura ternaria, puede servir como punto de partida para investigaciones sobre entrenamiento con pesos de baja precisión.
- Docencia y divulgación: ejemplo práctico de cuantización ternaria, transformadas de Hadamard y métricas de divergencia KL.

## Benchmarks y rendimiento

| Metrica | Este modelo | El modelo coronado que superó |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,06978 | 0,07253 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3,46 GB de pesos más overhead de ejecución; en Apple Silicon se comparte memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) por el formato MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB para margen.
- Opciones de despliegue: MTPLX (servidor compatible con OpenAI); el gemelo gguf funciona en el fork de llama.cpp de Dendrite.
- Latencia y throughput: no disponibles; al no incluir cabeza MTP, decodifica un token por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XVI-9B-MLX-2bit | 9,41 mil millones | no disponible | 2,25 bits (ternaria) | no disponible | Hugging Face (MLX) |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | no disponible | no disponible | 2 bits (ternaria) | no disponible | Hugging Face (MLX) |
| dendriteholdings/Ingot-XVI-9B-Q2 | no disponible | no disponible | 2 bits (ternaria) | no disponible | Hugging Face (gguf) |
| Qwen3.5-9B (profesor de referencia) | ~9 mil millones | no disponible | BF16 | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- La cuantización ternaria a 2,25 bits introduce degradación respecto al profesor; la KL publicada es de 0,06978, no cero.
- El formato `prism_hadamard_qwen35` no lo carga mlx-lm; requiere MTPLX, lo que limita la portabilidad.
- No incluye cabeza de borrador MTP, por lo que la decodificación especulativa no está disponible y el throughput es menor.
- Solo está empaquetado para Apple Silicon (MLX); no hay versión CUDA en este repositorio.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específico.
- Es un artefacto de competición con 0 descargas y 0 likes; no hay evidencia de uso en producción.
- El modelo base es un ajuste fino de un modelo de Prism ML; los créditos y posibles restricciones heredadas no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XVI-9B-MLX-2bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base gguf: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Gemelo gguf: https://huggingface.co/dendriteholdings/Ingot-XVI-9B-Q2
- MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
