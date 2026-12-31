# najdresearch/hami-model

## Resumen

Hami Model es un detector de datos personales identificables (PII) empaquetado como módulo WebAssembly, desarrollado por najdresearch. Combina reglas deterministas, validadores de campos estructurados y un detector de spans aprendido para árabe e inglés, y devuelve spans de caracteres tipados en lugar de etiquetas globales. Su ejecución es local, sin dependencia de servicios externos, lo que encaja con despliegues sensibles a la privacidad en navegador, edge o backend sin conexión.

La versión publicada corresponde a una vista previa de evaluación ("preview 1") y no a un modelo listo para producción: el propio autor indica que falló el gate de regresión, con fuga de PII anotada en 96 de 192 mensajes del panel árabe Bisher. La ejecución completa cubrió 14.786 registros previamente evaluados en 67 slices, manteniendo el conjunto sellado de evaluación aparte.

Arquitectura, número de parámetros, longitud de contexto y datos de entrenamiento no están disponibles en la información proporcionada; el repositorio ocupa 0,0 GB y no publica pesos en formatos convencionales como safetensors o GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: reglas, validadores de campos estructurados y detección aprendida de spans; empaquetada como WebAssembly (detalle de red no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (artefacto distribuido como `hami.wasm`) |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | `other`, nombre `hami-model-preview`, enlace en NOTICE.md |
| Formato de pesos | WebAssembly (`hami.wasm`) con sumatorio SHA256; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema es un pipeline de detección de entidades personales que suma tres componentes: reglas, validadores de campos estructurados (por ejemplo, formatos de correo o identificadores) y un detector aprendido de spans a nivel de carácter. La interfaz expone `detect()` sobre una cadena de texto y devuelve spans tipados; el SDK gestiona por separado las sustituciones (redacción) y la restauración.

Se distribuye como módulo WebAssembly verificable por digest (`shasum -a 256 -c SHA256SUMS`) y se consume desde JavaScript mediante `@najdresearch/hami@2026.12.31`. No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineación ni tamaño del modelo.

## Capacidades

- Detección de PII con salida de spans de caracteres tipados, en lugar de clasificación a nivel de documento.
- Soporte bilingüe árabe-inglés, orientado a mensajes y texto conversacional.
- Ejecución 100% local en WebAssembly, apta para entornos sin red y para navegador.
- Integración con SDK JavaScript en Node.js y navegador; carga explícita del binario `hami.wasm`.
- Verificación de integridad del artefacto mediante hash SHA-256.

## Casos de uso

- Redacción previa a envío a LLM: el detector marca correos, identificadores y otros spans sensibles en texto árabe o inglés antes de reenviar el contenido a un modelo remoto, con sustitución y restauración gestionadas por el SDK.
- Procesamiento en navegador de formularios o chats: al ejecutarse en WebAssembly sin red, el cliente puede señalar PII antes de subir los datos a un backend.
- Monitorización de logs y tickets de soporte: detección de identificadores personales en flujos backend para enmascarar antes de almacenar o indexar.
- Filtrado en pipelines de datos de evaluación: uso del detector para auditar conjuntos bilingües y localizar anotaciones de PII.
- Cumplimiento en sector sanitario o financiero: ejecución local sobre texto autorizado, evitando que datos identificativos salgan del perímetro.
- Análisis en dispositivos sin conectividad: despliegue en dispositivos con recursos limitados que no pueden alojar modelos de pesos grandes.

## Benchmarks y rendimiento

El autor documenta una evaluación de vista previa. Los datos disponibles son los siguientes:

| Panel | Resultado |
|---|---|
| Panel Bisher (árabe) | Fuga de PII anotada en 96 de 192 mensajes |
| Ejecución completa | 14.786 registros previamente evaluados en 67 slices |
| Conjunto sellado | Mantenido separado; resultados no publicados en la información disponible |
| Gate de regresión | Fallido según el aviso "Evaluation preview 1" |

No se han publicado métricas de precisión, recall, F1 ni latencias en la información disponible.

## Requisitos de hardware

- Al ser un módulo WebAssembly, no requiere GPU y puede ejecutarse en CPU tanto en navegador como en Node.js.
- VRAM: no aplica; el binario `hami.wasm` ocupa una fracción muy pequeña (repo de 0,0 GB), aunque no se detalla el tamaño exacto del binario.
- GPU recomendadas: no disponible (no se necesita GPU para inferencia en este formato).
- Cabida en GPU de consumo: no aplica.
- Opciones de despliegue: runtime WebAssembly (navegador o Node.js) mediante `@najdresearch/hami@2026.12.31`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la documentación disponible. Como referencia de categoría, los detectores de PII tipo NER (spaCy, Presidio, modelos PII específicos) difieren en licencia, formato y ejecución, pero no se dispone de datos de este repositorio para una comparación cuantitativa.

## Limitaciones y advertencias

- Versión de vista previa: el autor advierte que el modelo falló el gate de regresión.
- Falsos negativos documentados: 96 de 192 mensajes del panel árabe Bisher filtran PII anotada; no debe usarse como única barrera de redacción.
- Falsos positivos: el propio README indica que puede marcar texto ordinario.
- Cobertura lingüística limitada a árabe e inglés.
- Licencia `other` con nombre `hami-model-preview`: conviene revisar NOTICE.md antes de cualquier uso comercial; no se especifican términos de uso comercial en la información disponible.
- El tratamiento de sustituciones y restauración es responsabilidad del integrador y se gestiona fuera del detector.
- Uso indicado solo sobre datos para los que el operador esté autorizado a procesar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/najdresearch/hami-model
- Licencia y avisos (NOTICE.md): https://huggingface.co/najdresearch/hami-model/blob/main/NOTICE.md
- Repositorio y SDK: https://github.com/najdresearch/hami
- Resultados y protocolo de benchmark: https://github.com/najdresearch/evals/tree/a81dd57a70b7422255c7dca1b62d9a041278b34c/examples/hami-pii/preview-1
