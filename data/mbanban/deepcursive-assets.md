# mbanban/deepcursive-assets

## Resumen

DeepCursive assets es un repositorio de artefactos auxiliares (no un modelo de lenguaje) publicado por el desarrollador mbanban para el proyecto DeepCursive, una herramienta de sintesis y procesamiento de escritura manual digital. El repositorio contiene paquetes de estilos descargados automaticamente por el script de configuracion de DeepCursive (`./scripts/setup.sh` y el subcomando `deepcursive download-models`), y cada archivo se verifica contra un manifiesto `SHA256SUMS.txt` antes de descomprimirse.

Los artefactos incluyen un banco de simbolos manuscritos genericos derivado del dataset MathWriting de Google (aproximadamente 1,1 MB) y un paquete de estilo propio del autor llamado `zebornito`, con banco de simbolos, una linea de referencia y diacriticos del croata (aproximadamente 0,5 MB). Los pesos del modelo de formulas asociado se alojan por separado en el repositorio mbanban/deepcursive-formula-m.

Es relevante para quienes trabajan en generacion de tinta digital, reconocimiento de escritura manual o sistemas de sintesis caligrafica, pero conviene subrayar que este repositorio no contiene pesos de red neuronal ni una model card con especificaciones de arquitectura: es un contenedor de recursos de estilo y simbolos. El tamano del repositorio es de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de estilo, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el paquete `zebornito` incluye diacriticos del croata) |
| Licencia | mixta: CC BY-NC-SA 4.0 para el banco generico de simbolos; no comercial para el paquete `zebornito` |
| Formato de pesos | archivos `.tar.gz` con bancos de simbolos y lineas de referencia; manifiesto `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

No se describe arquitectura de red neuronal en la informacion disponible. El repositorio contiene recursos de estilo para DeepCursive: por un lado, `deepcursive-generic-symbols.tar.gz` es un banco de simbolos manuscritos genericos construido a partir de simbolos aislados del dataset MathWriting de Google; por otro, `deepcursive-style-zebornito.tar.gz` agrupa el estilo de escritura del propio autor, con su banco de simbolos, una linea de referencia y diacriticos del croata.

No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO) para estos artefactos. Los pesos del modelo de formulas, que si serian el componente aprendido, se encuentran en el repositorio mbanban/deepcursive-formula-m y quedan fuera del alcance de esta ficha.

## Capacidades

- Distribucion de paquetes de estilo para DeepCursive mediante `./scripts/setup.sh` y `deepcursive download-models`.
- Verificacion de integridad de cada archivo contra `SHA256SUMS.txt` antes de la descompresion.
- Banco de simbolos manuscritos genericos derivado de MathWriting para representar simbolos matematicos aislados.
- Paquete de estilo personal `zebornito` con banco de simbolos, linea de referencia y diacriticos del croata.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Configuracion inicial de DeepCursive: el script `setup.sh` descarga y verifica estos paquetes para dejar el entorno listo antes del primer uso.
- Reproduccion del estilo `zebornito`: util para generar tinta digital con la caligrafia del autor en demostraciones y pruebas del proyecto.
- Evaluacion de pipelines de escritura manual: el banco generico de simbolos sirve para probar el reconocimiento o la sintesis de simbolos matematicos aislados.
- Pruebas de integridad en CI: el manifiesto `SHA256SUMS.txt` permite validar que los artefactos descargados no se han corrompido en pipelines automatizados.
- Soporte de diacriticos del croata: el paquete `zebornito` facilita pruebas de escritura con caracteres especificos del croata.
- Referencia para crear estilos propios: la estructura de los paquetes (banco de simbolos, linea de referencia) sirve de plantilla para empaquetar nuevos estilos compatibles con DeepCursive.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos de red neuronal en este repositorio).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica a este repositorio; depende del modelo de formulas alojado en mbanban/deepcursive-formula-m.
- Opciones de despliegue: descarga mediante los scripts de DeepCursive; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: aproximadamente 1,6 MB de archivos comprimidos entre ambos paquetes.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| mbanban/deepcursive-assets | Paquetes de estilo y simbolos | ~1,6 MB | Mixta (CC BY-NC-SA 4.0 y no comercial) | Hugging Face |
| mbanban/deepcursive-formula-m | Pesos del modelo de formulas | no disponible | no disponible | Hugging Face |
| Google MathWriting | Dataset de simbolos matematicos manuscritos | no disponible | no disponible | Fuente original del banco generico |

No se dispone de informacion suficiente para comparar con otros repositorios de artefactos de estilo de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni contiene pesos de red neuronal; no debe evaluarse como tal.
- La licencia es mixta: el banco generico de simbolos queda bajo CC BY-NC-SA 4.0 y el paquete `zebornito` es no comercial, lo que restringe el uso comercial de los artefactos.
- El banco generico deriva de MathWriting de Google, por lo que hereda las condiciones de la licencia de origen.
- El paquete `zebornito` solo cubre la caligrafia del autor y los diacriticos del croata; no es un estilo generalizable.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto por tratarse de artefactos de estilo.
- El repositorio registra 0 descargas y 0 likes, y no cuenta con pipeline declarado; su madurez y soporte comunitario son limitados.
- La fecha de creacion indicada (2026-11-28) resulta anomala y conviene verificarla antes de tomar decisiones de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mbanban/deepcursive-assets
- Pesos del modelo de formulas: https://huggingface.co/mbanban/deepcursive-formula-m
- Repositorio del proyecto DeepCursive: https://github.com/matejban/deepcursive
