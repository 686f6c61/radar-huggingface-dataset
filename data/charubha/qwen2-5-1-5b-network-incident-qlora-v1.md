# Charubha/qwen2.5-1.5b-network-incident-qlora-v1

## Resumen

El adaptador `Charubha/qwen2.5-1.5b-network-incident-qlora-v1` es un ajuste fino mediante QLoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario Charubha. Su propósito es clasificar registros brutos de incidentes de red en cinco categorías (`dns_failure`, `routing_or_bgp`, `firewall_or_acl`, `link_or_interface`, `dhcp_or_ip_conflict`) y devolver un objeto JSON estructurado con diagnóstico, citas textuales de evidencia y pasos de resolución ordenados.

Se trata de un adaptador PEFT de bajo rango (LoRA) con 18.464.768 parámetros entrenables sobre un modelo de 907 millones de parámetros totales, lo que supone un 2,04 % del total. El contexto disponible es el heredado del modelo base Qwen2.5-1.5B-Instruct (32.768 tokens según la documentación de Qwen2.5, aunque no se especifica en la model card del adaptador).

Es relevante como ejemplo reproducible de ajuste fino con datos sintéticos y métricas públicas de evaluación, pero el propio autor advierte que todos los datos son sintéticos y no han sido validados por un experto en redes, por lo que no debe usarse en respuesta real a incidentes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 907.081.216 (modelo base); 18.464.768 entrenables en el adaptador (2,04 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del adaptador (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado con 4-bit NF4 double-quant (bitsandbytes) y cómputo en fp16; el adaptador en sí puede aplicarse sobre el modelo base en fp16, bf16 o cuantizado en 4/8 bits |
| Idiomas soportados | No disponible (no declarados) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA), librería `peft`, tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal y tokenizador BPE propio de Qwen2.5. El ajuste se realiza con QLoRA: el modelo base se carga en 4 bits NF4 con doble cuantización mediante `bitsandbytes` y cómputo en `torch.float16`. Los módulos LoRA (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) se aplican a todas las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

El conjunto de datos consta de 600 registros de incidentes sintéticos divididos en 420 de entrenamiento, 90 de validación y 90 de prueba, con controles estrictos de fuga por plantilla, entidad y n-gramas (0 duplicados, coseno TF-IDF máximo 0,393, por debajo del umbral 0,45). El entrenamiento se realizó con 4 epochs configurados pero se seleccionó el mejor checkpoint en la época 1 (val eval_loss = 0,9734), ya que las épocas 2 y 3 degradaron la pérdida de validación (1,104 y 1,177). Se usó `paged_adamw_8bit`, LR 2,0e-4, planificador coseno, batch efectivo 16 y semilla 42. La duración total fue de 690,2 s (unos 11,5 minutos) en una Tesla T4 de Colab. Se registró el run de MLflow con ID `22f8985b1fb941a78ca27a2f25a37d68`.

## Capacidades

- Generación de texto en formato JSON estructurado con las claves `category`, `probable_cause`, `evidence` y `troubleshooting_steps`.
- Clasificación en cinco categorías de incidentes de red: `dns_failure`, `routing_or_bgp`, `firewall_or_acl`, `link_or_interface`, `dhcp_or_ip_conflict`.
- Extracción de citas textuales literales del log de entrada como evidencia (`verbatim evidence`).
- Generación de pasos de resolución ordenados.
- Sigue un system prompt específico en inglés que restringe la salida a JSON válido sin bloques de código ni texto adicional.
- Capacidad conversacional heredada del modelo base Qwen2.5-1.5B-Instruct (chat template de Qwen2.5).
- Soporte multilingüe no declarado explícitamente para el adaptador; el prompt de sistema de referencia está en inglés.
- No hay evidencia de soporte de tool calling, agentes, razonamiento multi-paso ni visión en la información proporcionada.

## Casos de uso

- Clasificación de tickets de red en una cola de triaje: el adaptador asigna una de las cinco categorías a cada log o nota de ingeniero y devuelve el JSON en un formato directamente consumible por un sistema de enrutamiento de tickets.
- Extracción automática de evidencia para auditoría: el campo `evidence` contiene citas literales del log, lo que permite a un operador verificar la base del diagnóstico sin abrir el log original.
- Generación de borradores de runbook: el campo `troubleshooting_steps` produce una secuencia ordenada de acciones que puede mostrarse como sugerencia inicial al equipo de guardia.
- Evaluación comparativa de pipelines de diagnóstico: al ser un artefacto reproducible (SHA-256 de los ficheros de datos y prompt publicados, run de MLflow), sirve para comparar estrategias de ajuste fino o baselines de palabras clave con métricas objetivas.
- Demostración de QLoRA en entornos consumer: con 11,5 minutos de entrenamiento en una T4 y un adaptador de 0,1 GB, es un caso práctico de ajuste fino accesible para portafolios y docencia.
- Banco de pruebas para validación de esquemas JSON: el adaptador sirve como generador de salidas que pueden pasarse por validadores de esquema o decodificación restringida para probar infraestructura de post-procesado.
- Filtro previo en pipelines de observabilidad: combinado con un validador de esquema JSON, podría usarse en un laboratorio o entorno de staging para etiquetar logs sintéticos o anonimizados antes de revisión humana.

## Benchmarks y rendimiento

Evaluación sobre 90 logs sintéticos de prueba en Colab Tesla T4:

| Modelo | Accuracy | Macro F1 | Accuracy ambiguos (n=20) | JSON válido | Esquema válido | Evidencia literal | Latencia P50 / P95 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `keyword_baseline` | 36,7 % (33/90) | 0,4796 | 20,0 % (4/20) | N/A | N/A | N/A | N/A |
| `Qwen2.5-1.5B-Instruct` (base) | 42,2 % (38/90) | 0,3444 | 45,0 % (9/20) | 98,9 % | 95,6 % | 95,3 % | 9,7 s / 13,4 s |
| `qlora_v1` (este adaptador) | 85,6 % (77/90) | 0,8660 | 75,0 % (15/20) | 100,0 % | 97,8 % | 98,3 % | 14,5 s / 19,3 s |

Delta frente al modelo base: Macro F1 +0,5216; Accuracy +43,3 pp; accuracy en ambiguos +30,0 pp; esquema válido +2,2 pp; evidencia literal +3,0 pp.

F1 por categoría (n=18 por clase):

| Categoría | F1 base | F1 `qlora_v1` | Precisión | Recall |
|---|---:|---:|---:|---:|
| `dns_failure` | 0,1818 | 0,8750 | 1,0000 | 0,7778 |
| `routing_or_bgp` | 0,4348 | 0,8824 | 0,9375 | 0,8333 |
| `firewall_or_acl` | 0,1818 | 0,8333 | 0,8333 | 0,8333 |
| `link_or_interface` | 0,8182 | 0,9189 | 0,8947 | 0,9444 |
| `dhcp_or_ip_conflict` | 0,1053 | 0,8205 | 0,7619 | 0,8889 |

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3-3,5 GB de VRAM (más overhead de activaciones y KV cache), y en 4 bits NF4 ronda los 1,2-1,5 GB. Cabe en GPUs consumer de 8 GB o incluso de 6 GB con cuantización.
- GPU empleada en la evaluación: Tesla T4 (16 GB), con latencias de 14,5 s P50 y 19,3 s P95 para generaciones de hasta 256 tokens. El autor señala que el adaptador sin fusionar añade ~4,7 s de latencia P50 sobre el modelo base.
- GPUs recomendadas: cualquier consumer con ≥8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; también A100/H100 sin problema, aunque el modelo es pequeño para esas GPUs.
- Opciones de despliegue: `transformers` + `peft` (flujo del ejemplo de la model card), vLLM con adaptadores LoRA, TGI con soporte de adaptadores, llama.cpp/Ollama si se fusiona y convierte el adaptador a GGUF. Alternativamente se puede fusionar el LoRA en el modelo base (`merge_and_unload`) para reducir la latencia.
- Throughput y latencia detallados: solo se publican los valores P50/P95 de la T4 indicados arriba; no se ofrecen tokens/s.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoría en la model card. Las únicas referencias son el modelo base y un baseline de palabras clave:

| Modelo | Tipo | Parámetros | Contexto | Accuracy (test sintético) | Macro F1 | Licencia |
|---|---|---|---:|---:|---:|---|
| `keyword_baseline` | Reglas | N/A | N/A | 36,7 % | 0,4796 | N/A |
| `Qwen2.5-1.5B-Instruct` | LLM base | 1,5 B nominales (907 M efectivos declarados) | No disponible en el adaptador | 42,2 % | 0,3444 | No disponible |
| `qwen2.5-1.5b-network-incident-qlora-v1` | LLM + LoRA | 18,5 M entrenables sobre 907 M | Heredado del base | 85,6 % | 0,8660 | No disponible |

## Limitaciones y advertencias

- **Datos 100 % sintéticos**: el autor advierte explícitamente que los logs de entrenamiento, validación y prueba son sintéticos y no han sido verificados por un experto en redes. No debe utilizarse en respuesta real a incidentes en producción.
- **Salidas fuera de esquema**: en el conjunto de prueba, 2 logs de `dns_failure` que mencionaban "TLS handshake" produjeron una etiqueta fuera de esquema (`tls_failure`). No hubo salidas inválidas de JSON, pero sí ese desvío semántico; se recomienda validación de esquema con reintento o decodificación restringida.
- **Sobreajuste**: las épocas 2 y 3 degradaron la pérdida de validación (1,104 y 1,177 frente a 0,9734 en la época 1). El adaptador corresponde a la época 1; existe una carpeta `configs/qlora_v2.yaml` mencionada como mitigación.
- **Latencia añadida por el adaptador sin fusionar**: ~4,7 s P50 adicionales sobre el modelo base en T4; conviene fusionar el LoRA antes de desplegar.
- **Idiomas**: no se declaran idiomas soportados; el prompt de sistema y los ejemplos empleados están en inglés. El rendimiento en castellano no está medido.
- **Licencia**: no disponible; conviene consultar la licencia del modelo base Qwen2.5-1.5B-Instruct antes de cualquier uso comercial, pues el adaptador no la especifica.
- **Sesgo y alucinación**: no se publican estudios de sesgo ni tasas de alucinación más allá de la métrica de evidencia literal (98,3 % de salidas con citas verbatim correctas sobre el test). En producción, las alucinaciones en el campo `probable_cause` no serían detectables mediante esa métrica por sí sola.
- **Dominio cerrado**: solo cubre las cinco categorías entrenadas; incidentes fuera de esas clases podrían forzarse a una categoría incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charubha/qwen2.5-1.5b-network-incident-qlora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto: https://github.com/Charubha/network-incident-llm
- Run de MLflow: ID `22f8985b1fb941a78ca27a2f25a37d68` (no se proporciona URL directa)
