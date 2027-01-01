# hanzoai/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber 35B-A3B · MLX 4-bit es la edicion de Hanzo AI de un modelo especializado en ciberseguridad defensiva y seguridad de aplicaciones (appsec) perteneciente a la familia Zen 7. Se distribuye en formato MLX cuantizado a 4 bits para ejecucion en Apple Silicon y deriva del paquete canonico `zenlm/zen7-cyber-35b-a3b-mlx-4bit`, a su vez un fine-tune del modelo base `zenlm/zen7-35b-a3b`.

La arquitectura es un transformer hibrido con mezcla de expertos (MoE): 40 capas, 256 expertos enrutados de los que se activan 8 por token, y una ventana de posiciones configurada de 1.048.576. El empaquetado MLX asigna 4 bits a 586 modulos y 8 bits a 76, con grupos de cuantizacion de 64. El repositorio ocupa 31,4 GB repartidos en 8 archivos y 7 shards de safetensors.

Su relevancia radica en ofrecer un especialista de seguridad ejecutable localmente en equipos Apple con memoria unificada, bajo licencia Apache-2.0. No obstante, la propia model card advierte de que no acompanan informes de benchmarks, de que el manifiesto de release no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, y de que la certificacion de formato emparejado no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (40 capas, 256 expertos enrutados, 8 activos por token) |
| Parametros totales | 35B-A3B segun la nomenclatura del modelo; recuento sin verificar |
| Parametros activos | A3B (3B segun la nomenclatura); recuento sin verificar |
| Longitud de contexto | 1.048.576 posiciones (limite de configuracion; no implica calidad de recuperacion a esa longitud) |
| Tipos de cuantizacion | MLX 4-bit (586 modulos) y 8-bit (76 modulos), grupos de 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards; pesos de recurrencia en `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

El modelo emplea un diseno hibrido MoE con 40 capas y enrutamiento disperso: de 256 expertos disponibles se activan 8 por token, lo que reduce el coste de inferencia respecto a un modelo denso de tamano equivalente. La configuracion incluye `ple_layer_ids = [2]` y un limite de 1.048.576 posiciones. El paquete registra 57 tensores fusionados y un indice de 2.271 nombres de tensor distribuidos en 7 shards (31.391.799.481 bytes), mas 24.549.824 bytes de pesos de recurrencia.

La cuantizacion MLX aplica 4 bits a 586 modulos indexados y 8 bits a 76, siempre con grupos de 64. La model card identifica la release `v20261222-v2g-hardortho-a085` como sello de empaquetado, pero senala que el manifiesto de release no concuerda con los checksums actuales de `config.json` y `tokenizer_config.json`. No se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. Tampoco se detallan innovaciones de decodificacion o atencion mas alla de la configuracion descrita.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation`.
- Especializacion en ciberseguridad defensiva y appsec, segun la propia definicion del autor.
- Razonamiento multi-paso y soporte para flujos agenticos, orientado a casos de uso empresariales y de agentes (edicion Hanzo).
- Integracion con el ecosistema Hanzo: Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modos especiales (vision, audio, modo de razonamiento explicito): no disponible.

## Casos de uso

- Revision de codigo con foco en seguridad: analizar diffs y pull requests para detectar patrones de inyeccion, deserializacion insegura o gestion incorrecta de secretos; el modelo esta especializado en appsec y puede ejecutarse localmente en un Mac con MLX.
- Triaje de alertas SAST/DAST: clasificar y priorizar hallazgos de escaneres estaticos y dinamicos en pipelines de CI/CD, aprovechando la ventana de contexto configurada para incluir varios archivos o informes en una misma peticion (con cautela sobre la calidad de recuperacion a longitudes extremas).
- Asistente de respuesta a incidentes: resumir registros, trazas y notas de incidente en conversaciones multi-turno para acelerar la contencion y el analisis de causa raiz.
- Generacion de reglas y firmas de deteccion: redactar reglas de correlacion, expresiones de deteccion o politicas de seguridad a partir de descripciones en lenguaje natural.
- Auditoria de configuraciones e infraestructura como codigo: revisar manifiestos de Kubernetes, Terraform o politicas IAM y proponer correcciones con explicacion del riesgo.
- Formacion y simulacion defensiva: generar escenarios de ejercicios de seguridad y explicaciones didacticas para equipos internos, con despliegue local que evita enviar datos sensibles a terceros.
- Agentes de seguridad automatizados: integrar el modelo mediante `hanzo-engine` o la API de Hanzo para tareas encadenadas de reconocimiento defensivo y documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no acompana ningun informe de benchmarks para este paquete.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma fiable; el repositorio ocupa 31,4 GB en disco y el autor advierte que el recuento de parametros es sin verificar, por lo que no debe inferirse el consumo de memoria a partir de el.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (chips de la serie M) y no a GPU NVIDIA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere un Mac con Apple Silicon y memoria unificada suficiente para alojar los shards cuantizados.
- Opciones de despliegue: libreria MLX (formato nativo del paquete); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Verificacion de integridad: la model card recomienda descargar el repositorio en un directorio limpio y comprobar los archivos con `SHA256SUMS` (`shasum -a 256 -c SHA256SUMS`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen7-cyber-35b-a3b-mlx-4bit | 35B-A3B (sin verificar) | 1.048.576 posiciones (configuracion) | Sin benchmarks publicados | Apache-2.0 | Hugging Face, formato MLX |
| zenlm/zen7-cyber-35b-a3b-mlx-4bit | 35B-A3B (sin verificar) | 1.048.576 posiciones (configuracion) | Sin benchmarks publicados | Apache-2.0 | Hugging Face, formato MLX |
| zenlm/zen7-35b-a3b | 35B-A3B (sin verificar) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay idiomas adicionales declarados.
- El limite de contexto de 1.048.576 posiciones es una restriccion de configuracion y no garantiza calidad de recuperacion a esa longitud, segun la propia model card.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a otros modelos.
- El manifiesto de release no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los archivos publicados con ese sello de release.
- La certificacion de formato emparejado no esta verificada.
- El recuento de parametros esta sin verificar; no deben inferirse tamanos de pesos ni requisitos de memoria a partir de el.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible; como modelo de texto generativo, conviene validar sus salidas en contextos de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero la model card remite a `NOTICE` para atribuciones; conviene revisar el archivo de atribuciones antes de redistribuir.
- Restriccion de plataforma: el formato MLX limita su ejecucion a entornos Apple Silicon con la libreria MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen7-cyber-35b-a3b-mlx-4bit
- Modelo canonico: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Licencia: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/NOTICE
- Checksums: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
