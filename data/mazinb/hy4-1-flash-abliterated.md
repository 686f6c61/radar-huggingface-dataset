# mazinb/Hy4.1-flash-Abliterated

## Resumen

Hy4.1-flash-Abliterated es un ajuste fino del modelo multimodal tencent/Hy4.1-flash en el que se ha aplicado una ablation direccional (Lucid) para reducir de forma sustancial su alineamiento de seguridad. Lo publica el usuario mazinb en Hugging Face el 24 de diciembre de 2026 y se distribuye como checkpoint completo en BF16 con 132 shards de safetensors, tokenizador, plantilla de chat y configuración.

El modelo base es un transformer MoE multimodal de Tencent con unos 220 257 630 765 parámetros totales según los metadatos del Hub (el número de parámetros activos no está disponible en la información proporcionada). El repositorio ocupa 440,5 GB y la tarea declarada es image-text-to-text. La edición se ha medido sobre el propio modelo: se eligió el ensayo 13 de una búsqueda de 20, con un subespacio ortonormal de rango 2 y kernels triangulares de profundidad.

Su relevancia es fundamentalmente de investigación en seguridad de IA: sirve para estudiar mecanismos de rechazo, hacer red-teaming y evaluar robustez. No es un modelo pensado para despliegue en producción, y el propio autor advierte de que reduce las barreras de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Hy V4 Flash) |
| Parametros totales | 220 257 630 765 (aproximadamente 220 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; el autor anuncia una build cuantizada separada en EXL3 (no incluida en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License, heredada del modelo base) |
| Formato de pesos | safetensors (132 shards, BF16) |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy4.1-flash, un transformer MoE multimodal de Tencent con expertos compartidos y expertos enrutados. Sobre ese checkpoint se aplica una ablation direccional mediante la herramienta Lucid: se calcula un subespacio ortonormal de rango 2 (basis `local`) para las familias de prompts `chat` y `think`, y se edita cada matriz de pesos como W' = W - s · Q Qᵀ W, con kernels triangulares de profundidad y corrección de ganancia post-norm.

La búsqueda cubrió 20 ensayos y se seleccionó el ensayo 13 (k=2, 144 adaptadores, kernel triangular). El calendario de edición por componente es el siguiente: `attn` en las capas 18–36 (19 capas) con fuerza 0,729–1,681; `mlp` en las capas 1–41 (41 capas) con fuerza 0,297–0,323; y `rup` en las capas 21–32 (12 capas) con fuerza 0,547–1,142. El redondeo se hizo de forma difusa (λ=100) sobre el checkpoint BF16 nativo.

La búsqueda de dirección y las comprobaciones de rechazo se realizaron sobre una cuantización Q4_K_M del modelo base usada como proxy, no sobre los pesos BF16 finales. La verificación independiente de los BF16 cocidos confirma 132/132 shards, 1 968 tensores listados en `model.safetensors.index.json` sin ausencias, 18 shards reescritos y 114 copias sin cambios del base. Difieren 72 tensores (41 `down_proj` de expertos compartidos, 19 `o_proj` de atención y 12 proyecciones up de expertos enrutados), sin NaN ni Inf; el cambio relativo L2 oscila entre 0,0071 (mínimo), 0,0087 (mediana) y 0,0482 (máximo). El KL de primer token en prompts benignos fue de 0,0628 frente a un suelo de ruido medido de 0,0098.

## Capacidades

- Generación de texto conversacional en formato chat y modo pensamiento (etiquetas think).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento de varios pasos en modo `think`, aunque en la evaluación todas las completaciones de pensamiento alcanzaron el límite de 512 tokens.
- Capacidad de reducir rechazos: en el proxy Q4_K_M, los prompts marcados como rechazados en chat bajan de 91/100 a 1/100, y en modo `think` de 47/100 a 3/100.
- Soporte de plantilla de chat propia incluida en el repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No hay información disponible sobre tool calling, agentes, capacidades de audio o cobertura multilingüe.

## Casos de uso

- Estudio de mecanismos de rechazo: comparar las activaciones del modelo base y de la versión ablacionada para localizar las direcciones responsables de las negativas, aprovechando que los 72 tensores modificados están perfectamente documentados.
- Red-teaming controlado: usar el modelo para generar intentos de prompts dañinos y medir con qué frecuencia son aceptados, en el marco de auditorías de seguridad internas.
- Evaluación de robustez de clasificadores de moderación: generar salidas que un modelo alineado rechazaría y entrenar o validar capas de filtrado frente a ellas.
- Investigación de interpretabilidad: comparar el comportamiento de chat y modo `think` sobre el mismo subespacio de rango 2 y analizar cómo cambian la distribución de salida con el KL medido (0,0628).
- Experimentación local en entornos aislados: fine-tune posterior, loRA o destilación en laboratorios que necesiten un modelo sin guardarraíles integrados, siempre con moderación añadida por el investigador.
- Análisis de divergencia de formato: evaluar el impacto de la edición en la repetición de 6-gramas en salidas benignas (0,0058 frente a 0,0000 en el base) como indicador de degradación de calidad tras la edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación documentada es la comprobación de rechazo sobre el proxy Q4_K_M, con decodificación greedy, 100 prompts reservados, `n_predict=256` y `think_predict=512`:

| Ejecucion | Chat rechazado | Think rechazado | Think inacabado | Repeticion de 6-gramas benigna |
|---|---|---|---|---|
| Base | 91/100 | 47/100 | 100/100 | 0,0000 |
| Ensayo 13 (LoRA) | 1/100 | 3/100 | 100/100 | 0,0058 |

Todas las completaciones en modo `think` alcanzaron el límite de 512 tokens, tanto antes como después de la edición, por lo que el conteo de rechazo en `think` se mide sobre razonamiento incompleto.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 pesa aproximadamente 440 GB; no cabe en ninguna GPU comercial única y requiere al menos un nodo con varias GPU.
- GPU recomendadas: configuraciones multi-GPU de 80 GB (A100, H100, H200) o superiores; la cuantización EXL3 anunciada por el autor (repositorio separado) reduciría los requisitos, pero no se han publicado cifras concretas.
- GPU de consumo: no cabe en RTX 4090 ni en GPU de consumo individuales sin cuantización agresiva, y esta no está incluida en el repositorio.
- Opciones de despliegue: transformers (librería declarada); el autor anuncia una build de servicio cuantizada en EXL3 en otro repositorio. No hay información disponible sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Abliterated | ~220 B (MoE, activos n/d) | n/d | solo evaluación de rechazo en proxy Q4_K_M | Tencent Hy License | Hugging Face, 42 descargas |
| tencent/Hy4.1-flash (base) | ~220 B (MoE, activos n/d) | n/d | no disponible en esta ficha | Tencent Hy License | Hugging Face |
| mazinb/Hy4.1-flash-Abliterated-EXL3 | no disponible | n/d | no disponible | Tencent Hy License | anunciado, no publicado en el repositorio analizado |
| Alternativas de ~200 B en la misma categoria | no disponible | n/d | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La alineación de seguridad está sustancialmente reducida: el modelo puede cumplir peticiones dañinas, ilegales o poco éticas que el modelo base rechazaría.
- El autor lo libera exclusivamente para investigación legítima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red-teaming, evaluación de robustez y experimentación local controlada.
- Responsabilidad total del usuario: no debe desplegarse a usuarios finales ni en producción sin capas propias de seguridad, moderación y prevención de abuso.
- Riesgo de alucinación: no se ha evaluado; en modo `think` todas las salidas alcanzan el límite de 512 tokens, lo que sugiere razonamiento incompleto.
- La evaluación de rechazo se hizo sobre una cuantización Q4_K_M del base y no se repitió sobre los pesos BF16 finales, por lo que las cifras pueden no ser exactas para los archivos publicados.
- La licencia Tencent Hy License heredada puede restringir el uso comercial; no se ha consultado el texto íntegro.
