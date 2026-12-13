# Andandd/amy-checkpoints

## Resumen

Amy Checkpoints es un repositorio de puntos de control (checkpoints) de entrenamiento de un modelo denominado Amy, publicado por el usuario Andandd en Hugging Face. No se trata de un modelo listo para inferencia, sino de un archivo de estados intermedios de entrenamiento en formato `.pt` (PyTorch), cifrados con AES-256-GCM. El repositorio ocupa 53,5 GB y contiene 196 archivos distribuidos en dos directorios, además de un script de descifrado.

La información disponible no permite determinar la arquitectura del modelo, su tamaño exacto, el volumen de datos de entrenamiento ni el pipeline asociado. La model card menciona variantes de una arquitectura de 507M parámetros ("Earlier 507M architecture"), versiones EMA y SWA, y checkpoints de una arquitectura V2, lo que sugiere un modelo en desarrollo activo con al menos dos iteraciones arquitectónicas. También aparecen checkpoints asociados a técnicas de entrenamiento como curriculum learning, repetición espaciada y pérdida selectiva.

La relevancia de este repositorio es limitada para el público general: al estar cifrado y carecer de clave pública, no es posible cargar ni evaluar el modelo sin la clave de descifrado. Su interés es principalmente documental para quien siga el desarrollo del proyecto, o como ejemplo de distribución cifrada de artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se mencionan variantes "507M" y "V2" sin detalle) |
| Parametros totales | no disponible (referencia a una arquitectura anterior de 507M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch), cifrado con AES-256-GCM |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La model card únicamente documenta el empaquetado de los checkpoints: 22 archivos en `v1_cache_encrypted/` (mejores modelos, variantes EMA, SWA, hitos de entrenamiento de mayo de 2026 y metadatos de técnicas de entrenamiento) y 174 archivos en `v1_desktop_encrypted/` correspondientes a una serie completa de entrenamiento de abril de 2026, con pasos desde 1 hasta 16000.

Los nombres de los archivos revelan el uso de técnicas de optimización del entrenamiento: media móvil exponencial (EMA) de los pesos, media móvil estocástica (SWA), curriculum learning, repetición espaciada y pérdida selectiva. No hay información sobre el número de tokens, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

El cifrado se aplica por archivo con el esquema `[nonce de 12 bytes][texto cifrado + etiqueta de autenticación de 16 bytes]`, y la clave no se distribuye en el repositorio. El script `decrypt_checkpoints.py` requiere la variable de entorno `AMY_DECRYPT_KEY` para descifrar los checkpoints.

## Capacidades

- No se han documentado capacidades funcionales del modelo en la información disponible.
- No hay evidencia de soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se especifican capacidades multilingües.
- El repositorio contiene exclusivamente artefactos de entrenamiento cifrados, no un modelo empaquetado para inferencia.

## Casos de uso

- Archivado de experimentos de entrenamiento: el repositorio permite conservar y versionar 196 checkpoints de una serie de entrenamiento, útil para reproducir curvas de aprendizaje si se dispone de la clave.
- Recuperación tras fallo de entrenamiento: los hitos `amy_train_*` y `amy_emergency_*` permiten reanudar un entrenamiento desde un estado conocido.
- Comparación de variantes de pesos: las variantes EMA y SWA permiten evaluar el efecto de técnicas de promediado de pesos sobre el rendimiento final, siempre que se descifren.
- Auditoría de técnicas de entrenamiento: los checkpoints etiquetados con curriculum, repetición espaciada y pérdida selectiva sirven para estudiar el impacto de cada estrategia en el modelo.
- Distribución controlada de artefactos: el esquema de cifrado por archivo con clave externa es un patrón reutilizable para compartir pesos de forma restringida con colaboradores.
- Referencia para pipelines de descifrado: el script incluido puede adaptarse como base para automatizar la carga de checkpoints cifrados en un pipeline de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 53,5 GB en disco; se necesita ese espacio libre más el espacio adicional para los checkpoints descifrados (potencialmente similar).
- No se puede estimar la VRAM de inferencia porque se desconoce el tamaño total del modelo; la única referencia es una arquitectura anterior de 507M parámetros, que en fp16 requeriría aproximadamente 1 GB de VRAM solo para pesos.
- No hay información sobre GPUs recomendadas ni sobre si el modelo cabe en GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencia o throughput.
- Para el descifrado se requieren las dependencias `cryptography` y `huggingface_hub`, sin requisitos de GPU.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque se desconoce la arquitectura, el tamaño y la tarea del modelo Amy.

## Limitaciones y advertencias

- Los checkpoints están cifrados con AES-256-GCM y la clave no está en el repositorio; sin ella, el contenido es inaccesible.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma.
- El repositorio contiene estados intermedios de entrenamiento, no un modelo validado para producción; su uso en inferencia requeriría reconstruir la arquitectura y el tokenizador, que no se incluyen.
- Las fechas de creación y actualización (2026) y las referencias a entrenamientos de abril y mayo de 2026 deben tratarse con cautela, ya que no se ha verificado su coherencia.
- El tamaño del repositorio (53,5 GB) y la ausencia de documentación técnica hacen desaconsejable su descarga sin un objetivo claro.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Andandd/amy-checkpoints
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
